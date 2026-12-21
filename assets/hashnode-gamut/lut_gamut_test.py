"""Clip vs soft gamut compression in a S-Log3 -> Rec.709 LUT.
Builds two 33-point .cube files, runs a hue x saturation sweep through each with ffmpeg lut3d,
and prints neighbour-step statistics in Oklab. Needs: numpy, scipy, colour-science 0.4.x, ffmpeg.
Usage: python lut_gamut_test.py   (writes clip.cube, compress.cube, *_lut.png in the current folder)
"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, colour, subprocess, colorsys

CURVE, GAMUT = "S-Log3", "S-Gamut3.Cine"
M = colour.matrix_RGB_to_RGB(colour.RGB_COLOURSPACES[GAMUT], colour.RGB_COLOURSPACES["ITU-R BT.709"],
                             chromatic_adaptation_transform="CAT02")

def to_lin709(sig):
    return colour.log_decoding(sig, function=CURVE) @ M.T

def gamut_compress(lin, thr=0.8, lim=1.15, p=1.2):
    ach = np.max(lin, -1, keepdims=True)
    safe = np.where(np.abs(ach) < 1e-8, 1e-8, ach)
    d = (ach - lin) / np.abs(safe)
    s = (lim - thr) / (((1 - thr) / (lim - thr)) ** -p - 1) ** (1 / p)
    over = d > thr
    dc = np.where(over, thr + s * ((d - thr) / s) / (1 + (np.maximum(d - thr, 0) / s) ** p) ** (1 / p), d)
    out = ach - dc * np.abs(safe)
    return np.where(ach <= 0, lin, out)

# Tone curve fitted (12/16) to the average of the manufacturers' own log-to-709 LUTs
# (Fujifilm F-Log2 to WDR BT.709, Panasonic VLog_to_V709) measured on a grey ramp,
# with a longer highlight roll-off so bright skies keep detail.
from scipy.interpolate import PchipInterpolator as _P
_STOPS = np.array([-12, -8, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 6, 9])
_OKL   = np.array([0.0, 0.03, 0.095, 0.13, 0.185, 0.27, 0.37, 0.495, 0.625, 0.74, 0.835, 0.905, 0.965, 1.0])
_TC = _P(_STOPS, _OKL ** 3)          # Oklab L of grey ~ cube root of luminance
def _tone(x):
    x = np.maximum(x, 1e-12)
    st = np.clip(np.log2(x / 0.18), -12, 9)
    return np.clip(_TC(st), 0, 1)

def drt(lin):
    """filmic display transform, hue-preserving with a smooth path to white.
    Tone curve is applied to the max channel; ratios are kept and blended toward
    white as the tone-mapped value approaches 1."""
    lin = np.maximum(lin, 0)
    n = np.max(lin, -1, keepdims=True)
    t = _tone(n)
    ratio = np.where(n > 1e-9, lin / np.maximum(n, 1e-9), 1.0)
    w = np.clip((t - 0.7) / 0.3, 0, 1) ** 2
    y_norm = t * (ratio * (1 - w) + w)
    return np.clip(y_norm, 0, 1) ** (1 / 2.4)

_M1 = np.array([[0.4122214708,0.5363325363,0.0514459929],[0.2119034982,0.6806995451,0.1073969566],[0.0883024619,0.2817188376,0.6299787005]])
_M2 = np.array([[0.2104542553,0.7936177850,-0.0040720468],[1.9779984951,-2.4285922050,0.4505937099],[0.0259040371,0.7827717662,-0.8086757660]])
def _rgb2oklab(lin):
    lms = np.cbrt(lin @ _M1.T); return lms @ _M2.T

def write_cube(path, data, n=33):
    with open(path, "w", newline="\n") as f:
        f.write(f"LUT_3D_SIZE {n}\nDOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n")
        for p in data: f.write(f"{p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n")

W, H = 720, 240
hues = np.linspace(0, 1, W, endpoint=False); sats = np.linspace(0.3, 1.0, H)[::-1]
cam = np.array([[colorsys.hsv_to_rgb(h, s, 1.0) for h in hues] for s in sats]) * 0.36   # +1 stop over 18% grey
print("pixels with a negative Rec.709 channel: %.1f%%" % (100 * ((cam.reshape(-1, 3) @ M.T) < 0).any(-1).mean()))
sig = colour.log_encoding(cam.reshape(-1, 3), function=CURVE)
(np.clip(sig, 0, 1) * 65535).astype("<u2").tofile("sig.raw")

n = 33; g = np.linspace(0, 1, n); b, gg, r = np.meshgrid(g, g, g, indexing="ij")
grid = np.stack([r, gg, b], -1).reshape(-1, 3)                    # .cube order: red fastest
for mode in ["clip", "compress"]:
    lin = to_lin709(grid)
    lin = np.maximum(lin, 0) if mode == "clip" else gamut_compress(lin)
    write_cube(f"{mode}.cube", np.clip(np.nan_to_num(drt(lin)), 0, 1))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb48le", "-s", f"{W}x{H}",
                    "-i", "sig.raw", "-vf", f"lut3d=file={mode}.cube:interp=tetrahedral", "-f", "rawvideo",
                    "-pix_fmt", "rgb48le", f"{mode}_out.raw"], check=True)
    o = np.fromfile(f"{mode}_out.raw", "<u2").reshape(H, W, 3) / 65535
    top = o[:H // 4]
    lab = _rgb2oklab(top.reshape(-1, 3) ** 2.4).reshape(top.shape)
    step = np.linalg.norm(np.diff(lab, axis=1), axis=-1)
    print(f"{mode:9s} max step {step.max():.4f}  p99 {np.percentile(step, 99):.4f}  flat {100*(step < 3e-4).mean():.1f}%")
