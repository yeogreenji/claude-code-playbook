---
title: "클로드 코드 훅 설정: 위험 명령·.env 수정을 자동으로 막는 법 (복붙용 코드)"
description: "클로드 코드(Claude Code) 훅으로 rm -rf, git reset --hard, .env·잠금 파일 수정, main 직접 커밋, 테스트 없는 완료를 막는 설정. settings.json 연결법과 시험 방법까지."
lang: ko
---

# 클로드 코드 훅 설정: 위험 명령·.env 수정을 자동으로 막는 법 (복붙용 코드)

클로드 코드에 규칙을 "부탁"하는 것과 "강제"하는 것은 다릅니다. CLAUDE.md에 쓴 규칙은 대부분 지켜지지만, 훅은 어길 수 없습니다. 이 페이지는 바로 붙여 쓰는 훅 코드와 연결 방법을 정리합니다.

## 훅 기본: 규칙을 "부탁"이 아니라 "강제"로

훅은 클로드 코드가 정해진 시점에 실행하는 셸 명령입니다. 규칙이 **강제되는 유일한 곳**입니다. 도구 실행 직전(<code>PreToolUse</code>) 훅이 종료 코드 <code>2</code>로 끝나면 그 실행은 막히고, 훅이 stderr에 쓴 메시지가 에이전트에게 전달되어 다른 방법을 찾게 됩니다.

### 주요 시점

| 이벤트 | 언제 | 대표 용도 |
|---|---|---|
| <code>PreToolUse</code> | 도구 실행 직전 | 위험 명령·파일 차단 |
| <code>PostToolUse</code> | 도구 실행 직후 | 수정한 파일 자동 포맷 |
| <code>Stop</code> | 에이전트가 응답을 끝내려 할 때 | 테스트 강제 실행 |
| <code>SessionStart</code> | 세션 시작 | 브랜치·변경 사항 요약 주입 |
| <code>Notification</code> | 사용자 확인이 필요할 때 | 데스크톱 알림 |

### 종료 코드 규칙

- <code>exit 0</code> · 통과
- <code>exit 2</code> · 차단. stderr 내용이 에이전트에게 전달됨
- 그 외 · 에러로 표시되지만 실행은 계속됨

### settings.json에 연결하는 법

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-bash.sh" }
        ]
      }
    ]
  }
}
```

- <code>matcher</code>는 도구 이름입니다. <code>Bash</code>, <code>Edit|Write|MultiEdit</code>, <code>Read</code> 등.
- <code>$CLAUDE_PROJECT_DIR</code>는 프로젝트 루트를 가리켜서 하위 폴더에서도 경로가 맞습니다.
- 훅 스크립트는 이벤트 정보를 JSON으로 stdin에 받습니다. 이 책의 훅은 모두 <code>jq</code>로 읽으므로 먼저 설치하세요.

```bash
# macOS
brew install jq
# Ubuntu / WSL
sudo apt install jq
# Windows (winget)
winget install jqlang.jq
```

스크립트를 만든 뒤에는 실행 권한을 주세요: <code>chmod +x .claude/hooks/*.sh</code>

## 안전장치 훅 4종 (전체 코드)

모든 스크립트는 <code>.claude/hooks/</code>에 저장하고 <code>chmod +x</code> 하세요. 연결은 위 settings.json 형식으로, 각 훅에 적힌 이벤트와 matcher를 쓰면 됩니다. 커밋 속 API 키 검사, main 직접 커밋 차단, git 훅 우회 차단, DB 마이그레이션 보호 훅은 아래 Pro에 들어 있습니다.

### ① 비밀 파일·잠금 파일 보호 · protect-files.sh

연결: <code>PreToolUse</code>, matcher <code>Edit|Write|MultiEdit</code>

```bash
#!/usr/bin/env bash
# 비밀 파일, 잠금 파일, .git 내부 수정을 막는다.
set -euo pipefail
input="$(cat)"
path="$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty')"
[ -z "$path" ] && exit 0

case "$path" in
  *.env|*.env.*|*/.env|*/.env.*|*/secrets/*|*.pem|*.key)
    echo "Blocked: $path looks like a secret. Ask the user to edit it." >&2; exit 2 ;;
  */package-lock.json|*/pnpm-lock.yaml|*/yarn.lock|*/poetry.lock|*/uv.lock|*/Cargo.lock)
    echo "Blocked: $path is a lockfile. Change dependencies with the package manager instead." >&2; exit 2 ;;
  */.git/*)
    echo "Blocked: do not edit .git internals." >&2; exit 2 ;;
esac
exit 0
```

차단 메시지를 영어로 둔 이유: 에이전트가 읽는 메시지라 영어가 가장 안정적으로 이해됩니다. 한국어로 바꿔도 동작합니다.

### ② 되돌리기 어려운 명령 차단 · block-dangerous-bash.sh

연결: <code>PreToolUse</code>, matcher <code>Bash</code>

```bash
#!/usr/bin/env bash
# 되돌리기 어려운 명령 몇 가지를 막는다.
set -euo pipefail
input="$(cat)"
cmd="$(printf '%s' "$input" | jq -r '.tool_input.command // empty')"
[ -z "$cmd" ] && exit 0

deny() { echo "Blocked: $1. If this is really needed, ask the user to run it." >&2; exit 2; }

grep -Eq 'rm[[:space:]]+-[a-zA-Z]*r[a-zA-Z]*f?[[:space:]]+(/|~|\$HOME)([[:space:]]|$)' <<<"$cmd" && deny "recursive delete of / or home"
grep -Eq 'git[[:space:]]+push.*(--force|-f)([[:space:]]|$)' <<<"$cmd" && grep -Eq '(main|master)' <<<"$cmd" && deny "force push to main/master"
grep -Eq 'git[[:space:]]+reset[[:space:]]+--hard' <<<"$cmd" && deny "git reset --hard discards work"
grep -Eq '(curl|wget)[^|]*\|[[:space:]]*(sudo[[:space:]]+)?(ba)?sh' <<<"$cmd" && deny "piping a download into a shell"
grep -Eiq 'drop[[:space:]]+(table|database)' <<<"$cmd" && deny "DROP TABLE/DATABASE"
exit 0
```

### ③ 수정한 파일 자동 포맷 · format-on-edit.sh

연결: <code>PostToolUse</code>, matcher <code>Edit|Write|MultiEdit</code>. 절대 차단하지 않습니다. 포맷 문제로 에이전트를 멈출 가치는 없으니까요.

```bash
#!/usr/bin/env bash
# 방금 수정한 파일을 설치된 포매터로 정리한다.
input="$(cat)"
path="$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty')"
[ -z "$path" ] || [ ! -f "$path" ] && exit 0

case "$path" in
  *.ts|*.tsx|*.js|*.jsx|*.json|*.css|*.md)
    command -v npx >/dev/null && npx --no-install prettier --write "$path" >/dev/null 2>&1 ;;
  *.py)
    command -v ruff >/dev/null && ruff format "$path" >/dev/null 2>&1 ;;
  *.go)
    command -v gofmt >/dev/null && gofmt -w "$path" ;;
  *.rs)
    command -v rustfmt >/dev/null && rustfmt "$path" >/dev/null 2>&1 ;;
esac
exit 0
```

### ④ "다 됐어요" 전에 테스트 강제 · run-tests-on-stop.sh

연결: <code>Stop</code> (matcher 없음). 테스트가 실패하면 에이전트가 끝내지 못하고 실패 내용을 받아 계속 고칩니다.

```bash
#!/usr/bin/env bash
# 끝내기 직전 빠른 테스트를 돌린다. 실패하면 exit 2 로 계속 작업하게 한다.
# 테스트 명령은 settings.json 의 "env" 에 CLAUDE_TEST_CMD 로 넣는다.
input="$(cat)"
# 무한 반복 방지: 이번 종료 시도에서 이미 한 번 막았다면 끝내게 둔다.
[ "$(printf '%s' "$input" | jq -r '.stop_hook_active // false')" = "true" ] && exit 0
cmd="${CLAUDE_TEST_CMD:-}"
[ -z "$cmd" ] && exit 0
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
# 바뀐 게 없으면 건너뛴다 (질문·설명만 한 경우 빠르게).
if command -v git >/dev/null && git rev-parse --git-dir >/dev/null 2>&1; then
  [ -z "$(git status --porcelain)" ] && exit 0
fi
out="$(timeout "${CLAUDE_TEST_TIMEOUT:-300}" bash -c "$cmd" 2>&1)"; code=$?
[ $code -eq 0 ] && exit 0
{ echo "Tests failed (\`$cmd\`, exit $code). Fix them before finishing. Last 40 lines:"; printf '%s\n' "$out" | tail -n 40; } >&2
exit 2
```

> <b>stop_hook_active 확인이 중요한 이유</b> · 이 줄이 없으면 에이전트가 고칠 수 없는 테스트 때문에 끝없이 재시도합니다. 이 줄이 있으면 한 번 더 시도한 뒤 멈추고, 무엇이 아직 실패하는지 알려 줍니다. macOS 기본 환경에는 <code>timeout</code> 명령이 없을 수 있습니다. 없으면 <code>brew install coreutils</code> 후 <code>gtimeout</code>으로 바꾸거나 timeout 부분을 지우세요.

## 훅이 안 돌 때 점검표

### 먼저 손으로 시험하기

훅은 믿기 전에 직접 돌려 봐야 합니다. 프로젝트 루트에서:

```bash
# 위험 명령이 막히는지 (exit 2 가 나와야 정상)
echo '{"tool_input":{"command":"git reset --hard"}}' \
  | .claude/hooks/block-dangerous-bash.sh; echo "exit $?"

# 평범한 명령은 통과하는지 (exit 0)
echo '{"tool_input":{"command":"npm test"}}' \
  | .claude/hooks/block-dangerous-bash.sh; echo "exit $?"

# .env 수정이 막히는지 (exit 2)
echo '{"tool_input":{"file_path":"/app/.env"}}' \
  | .claude/hooks/protect-files.sh; echo "exit $?"

# Stop 훅 무한 반복 방지가 되는지 (항상 exit 0)
echo '{"stop_hook_active":true}' \
  | .claude/hooks/run-tests-on-stop.sh; echo "exit $?"
```

### 증상별 해결

| 증상 | 원인과 해결 |
|---|---|
| 훅이 아예 실행 안 됨 | 실행 권한 없음 → <code>chmod +x .claude/hooks/*.sh</code> |
| 훅이 아예 실행 안 됨 | matcher 오타 → 도구 이름은 대소문자까지 정확히(<code>Bash</code>, <code>Edit</code>) |
| 설정을 고쳤는데 그대로 | 클로드 코드를 다시 시작하거나 <code>/hooks</code>에서 확인 |
| <code>jq: command not found</code> | jq 설치  |
| <code>No such file or directory</code> | 경로에 <code>"$CLAUDE_PROJECT_DIR"</code>를 따옴표째 썼는지 확인 |
| 모든 명령이 막힘 | 위 방법으로 평범한 입력을 넣어 exit 코드 확인. 정규식이 너무 넓음 |
| Stop 훅이 끝없이 반복 | <code>stop_hook_active</code> 확인 줄이 있는지 |
| 막혔는데 에이전트가 이유를 모름 | 메시지를 stdout이 아니라 stderr(<code>>&2</code>)로 썼는지 |
| 윈도우에서 실행 안 됨 | 줄바꿈이 CRLF → 에디터에서 LF로 저장, Git Bash/WSL에서 실행 |
| JSON 오류로 설정 전체가 무시됨 | 쉼표·따옴표 확인. <code>jq . .claude/settings.json</code>으로 검사 |

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** 에는 이 페이지의 훅을 포함한 시험된 안전장치 훅 10종, 스택별 CLAUDE.md 템플릿 8종, 서브에이전트 12종, 설치 스크립트가 들어 있습니다(영문).

[영문 가이드 전체 보기](https://yeogreenji.github.io/claude-code-playbook/)

*Anthropic과 관계없는 비공식 가이드입니다. 2026년 12월 기준.*
