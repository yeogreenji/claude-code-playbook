---
title: "클로드 코드 권한 설정: settings.json allow·deny 템플릿 (매번 묻지 않게)"
description: "클로드 코드(Claude Code)가 명령마다 허용을 묻지 않게 하고, .env 읽기와 위험 명령은 영구 차단하는 settings.json 권한 설정. 규칙 문법과 스택별 예시."
lang: ko
---

# 클로드 코드 권한 설정: settings.json allow·deny 템플릿 (매번 묻지 않게)

"이 명령을 실행할까요?"를 하루에 수십 번 누르고 있다면 권한 규칙을 쓸 때입니다. 안전한 명령은 한 번에 허용하고, 위험한 것은 영구 차단합니다.

## 한 장으로 보는 6가지 설정 도구

| 도구 | 파일 위치 | 하는 일 | 언제 쓰나 |
|---|---|---|---|
| **CLAUDE.md** | 프로젝트 루트 (하위 폴더에도 가능) | 세션 시작 때 읽는 규칙서 | 명령어, 폴더 구조, 팀 규칙 |
| **권한** | <code>.claude/settings.json</code>의 <code>permissions</code> | 명령·파일별로 허용/확인/차단 | 매번 묻는 게 귀찮을 때, 절대 막을 것 |
| **훅** | <code>.claude/settings.json</code>의 <code>hooks</code> + 스크립트 | 정해진 시점에 스크립트 실행, 차단 가능 | 반드시 지켜야 하는 규칙 |
| **서브에이전트** | <code>.claude/agents/이름.md</code> | 별도 맥락에서 일하는 전문 도우미 | 리뷰, 테스트 작성, 버그 추적 |
| **슬래시 명령** | <code>.claude/commands/이름.md</code> | <code>/이름</code>으로 부르는 저장된 지시 | 자주 쓰는 지시 반복 |
| **스킬** | <code>.claude/skills/이름/SKILL.md</code> | 필요할 때 에이전트가 스스로 꺼내 쓰는 절차 | 정해진 순서가 있는 작업 |
| **MCP** | <code>.mcp.json</code> 또는 <code>claude mcp add</code> | 외부 도구·데이터 연결 | DB, 브라우저, 사내 시스템 |

### 개인 설정과 팀 설정

| 파일 | 적용 범위 | git 커밋 |
|---|---|---|
| <code>~/.claude/settings.json</code> | 내 컴퓨터의 모든 프로젝트 | 안 함 |
| <code>.claude/settings.json</code> | 이 프로젝트, 팀 전체 | 함 |
| <code>.claude/settings.local.json</code> | 이 프로젝트, 나만 | 안 함 |

> <b>팁</b> · 클로드 코드 안에서 <code>/permissions</code>를 치면 지금 적용 중인 권한 규칙과 그 규칙이 어느 파일에서 왔는지 볼 수 있습니다. <code>/hooks</code>는 등록된 훅을, <code>/agents</code>는 서브에이전트를, <code>/mcp</code>는 연결된 MCP 서버를 보여 줍니다.

## 권한 설정: 묻지 않게, 위험한 건 영원히 막게

클로드 코드는 명령을 실행하거나 파일을 고치기 전에 묻습니다. 안전하지만, 하루에 <code>npm test</code> 허용을 50번 누르는 건 낭비입니다. 권한 규칙으로 **안전한 건 한 번에 허용하고, 위험한 건 영구 차단**합니다.

### 세 가지 목록

```json
{
  "permissions": {
    "allow": [],
    "ask": [],
    "deny": []
  }
}
```

- **allow** · 묻지 않고 실행
- **ask** · allow에 걸려도 항상 물어봄
- **deny** · 절대 실행 안 함. 에이전트에게 막혔다고 알림

여러 규칙이 동시에 맞으면 **deny가 ask를 이기고, ask가 allow를 이깁니다**. 그래서 넓게 허용하고 예외만 깎아 낼 수 있습니다.

### 규칙 문법

| 규칙 | 해당하는 것 |
|---|---|
| <code>Bash(npm run test)</code> | 정확히 그 명령 |
| <code>Bash(npm run test:*)</code> | 그 명령 + 뒤에 붙는 모든 인자 |
| <code>Bash(git diff:*)</code> | <code>git diff</code>, <code>git diff --cached</code> 등 |
| <code>Read(./.env)</code> | 프로젝트 루트의 .env 읽기 |
| <code>Read(./secrets/**)</code> | secrets/ 아래 전부 |
| <code>Edit(./src/**)</code> | src/ 아래 파일 수정 |
| <code>WebFetch(domain:docs.python.org)</code> | 그 도메인에서 가져오기 |
| <code>mcp__github</code> | github라는 MCP 서버의 모든 도구 |

<code>:*</code>는 명령 앞부분이 같으면 허용한다는 뜻입니다. 클로드 코드는 셸 연산자를 구분하므로 <code>Bash(npm run test:*)</code>를 허용해도 <code>npm run test && rm -rf build</code>까지 허용되지는 않습니다.

### 바로 쓰는 시작 설정

<code>.claude/settings.json</code>에 넣고 명령어만 내 프로젝트에 맞게 바꾸세요.

```json
{
  "permissions": {
    "allow": [
      "Bash(npm run lint)",
      "Bash(npm run test:*)",
      "Bash(npm run build)",
      "Bash(git status)",
      "Bash(git diff:*)",
      "Bash(git log:*)",
      "Bash(ls:*)",
      "Edit(./src/**)",
      "Edit(./tests/**)"
    ],
    "ask": [
      "Bash(git push:*)",
      "Bash(npm install:*)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)",
      "Edit(./package-lock.json)",
      "Bash(curl:*)",
      "Bash(rm -rf:*)"
    ]
  }
}
```

### 이렇게 고른 이유

- **읽기 전용 git 명령과 테스트·린트·빌드**는 가장 자주 쓰고 가장 덜 위험합니다.
- **push와 패키지 설치**는 되돌리기 어렵거나 공급망 위험이 있으므로 매번 확인합니다.
- **.env와 secrets/ 읽기 차단**은 키가 대화 기록에 남는 것을 막습니다.
- **curl 차단**은 에이전트가 외부로 데이터를 보내거나 수상한 스크립트를 받는 경로를 줄입니다. API를 호출해야 하는 프로젝트라면 ask로 옮기세요.

### 스택별로 바꿀 곳

| 스택 | allow에 넣을 명령 |
|---|---|
| Python | <code>Bash(pytest:*)</code>, <code>Bash(ruff check:*)</code>, <code>Bash(mypy:*)</code> |
| Go | <code>Bash(go test:*)</code>, <code>Bash(go build:*)</code>, <code>Bash(go vet:*)</code> |
| Rust | <code>Bash(cargo check:*)</code>, <code>Bash(cargo test:*)</code>, <code>Bash(cargo clippy:*)</code> |
| pnpm 모노레포 | <code>Bash(pnpm --filter:*)</code>, <code>Bash(pnpm turbo run:*)</code> |

> <b>주의</b> · deny의 Read 규칙은 클로드 코드의 읽기 도구를 막습니다. 에이전트가 <code>cat .env</code> 같은 셸 명령으로 우회하는 경우까지 확실히 막으려면 파일 보호 훅을 함께 쓰고, 셸에서 .env를 읽는 명령도 deny에 추가하세요(예: <code>Bash(cat .env:*)</code>).

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** 에는 이 페이지의 훅을 포함한 시험된 안전장치 훅 10종, 스택별 CLAUDE.md 템플릿 8종, 서브에이전트 12종, 설치 스크립트가 들어 있습니다(영문).

[영문 가이드 전체 보기](https://yeogreenji.github.io/claude-code-playbook/)

*Anthropic과 관계없는 비공식 가이드입니다. 2026년 12월 기준.*
