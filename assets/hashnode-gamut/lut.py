import sys; sys.path.insert(0,'/mnt/project-files/brie-lab/lut-pack/src')
import warnings; warnings.filterwarnings("ignore")
import looks, numpy as np, colour, subprocess, colorsys
W,H=720,240; prof="SLog3"
curve,gam=looks.PROFILES[prof]
M=colour.matrix_RGB_to_RGB(colour.RGB_COLOURSPACES[gam],colour.RGB_COLOURSPACES["ITU-R BT.709"],chromatic_adaptation_transform="CAT02")
hues=np.linspace(0,1,W,endpoint=False); sats=np.linspace(0.3,1.0,H)[::-1]
cam=np.array([[colorsys.hsv_to_rgb(h,s,1.0) for h in hues] for s in sats])*0.36
sig=colour.log_encoding(cam.reshape(-1,3),function=curve)
(np.clip(sig,0,1)*65535).astype('<u2').tofile('sig.raw')
n=33; g=np.linspace(0,1,n); b,gg,r=np.meshgrid(g,g,g,indexing='ij'); grid=np.stack([r,gg,b],-1).reshape(-1,3)
for mode in ["clip","compress"]:
    lin=looks.to_lin709(grid,prof)
    l=np.maximum(lin,0) if mode=="clip" else looks.gamut_compress(lin)
    d=np.clip(np.nan_to_num(looks.drt(l)),0,1)
    looks.write_cube(f"{mode}.cube",d,mode)
    subprocess.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb48le","-s",f"{W}x{H}","-i","sig.raw","-vf",f"lut3d=file={mode}.cube:interp=tetrahedral","-f","rawvideo","-pix_fmt","rgb48le",f"{mode}_out.raw"],check=True)
    o=np.fromfile(f"{mode}_out.raw","<u2").reshape(H,W,3)/65535
    from PIL import Image; Image.fromarray((o*255+.5).astype('u1')).save(f"{mode}_lut.png")
    lab=looks._rgb2oklab(o.reshape(-1,3)**2.4).reshape(H,W,3)
    step=np.linalg.norm(np.diff(lab[:H//4],axis=1),axis=-1)
    print(mode,"via 33pt LUT: max step %.4f p99 %.4f"%(step.max(),np.percentile(step,99)))
