---
title: "CLAUDE.md 작성법: 클로드 코드가 지키는 규칙서 템플릿 (Next.js·Python·Go·Rust)"
description: "클로드 코드(Claude Code)의 CLAUDE.md 잘 쓰는 5원칙, 넣으면 안 되는 것, 바로 쓰는 범용 템플릿과 Next.js·React·FastAPI·Go·Rust·모노레포 예시."
lang: ko
---

# CLAUDE.md 작성법: 클로드 코드가 지키는 규칙서 템플릿 (Next.js·Python·Go·Rust)

CLAUDE.md는 클로드 코드가 세션을 시작할 때 읽는 프로젝트 규칙서입니다. 길게 쓰면 맥락만 차지하고, 짧고 정확하게 쓰면 실수가 눈에 띄게 줄어듭니다.

## CLAUDE.md: 프로젝트 규칙서 쓰는 법

클로드 코드는 세션을 시작할 때 프로젝트 루트의 <code>CLAUDE.md</code>를 읽습니다. 하위 폴더에 있는 <code>CLAUDE.md</code>는 그 폴더의 파일을 다룰 때 읽습니다. 처음 만들 때는 클로드 코드 안에서 <code>/init</code>을 치면 코드를 훑어보고 초안을 만들어 줍니다. 그 초안을 아래 원칙대로 다듬으세요.

### 잘 쓴 CLAUDE.md의 5가지 원칙

1. **짧게.** 매 세션 맥락을 차지합니다. 한 화면(60줄 안팎)이 목표입니다.
2. **명령어는 그대로 복사 가능하게.** "테스트 돌려" 대신 <code>npm test -- --run src/cart.test.ts</code>.
3. **빠른 명령을 먼저.** 파일 하나 테스트, 타입 검사처럼 몇 초 걸리는 것을 위에 둡니다. 전체 빌드는 마지막에 한 번.
4. **"하지 마"보다 "대신 이렇게".** "잠금 파일 수정 금지" 대신 "의존성은 <code>npm install 패키지</code>로만 바꾼다".
5. **끝내기 전 할 일을 적기.** "끝났다고 말하기 전에 타입 검사와 바뀐 파일의 테스트를 돌리고 결과를 보고한다."

### 들어가면 안 되는 것

- 비밀번호, API 키, 사내 주소 (git에 올라갑니다)
- 코드를 보면 알 수 있는 긴 설명 (폴더별 파일 목록 등)
- 매번 바뀌는 내용 (이번 주 할 일 등은 이슈에)
- 린터가 이미 잡는 스타일 규칙 (포매터에 맡기기)

### 범용 템플릿

```markdown
# 프로젝트 메모 (코딩 에이전트용)

## 이 프로젝트는
<한 문단: 무엇을 하는지, 누가 쓰는지, 절대 깨지면 안 되는 것>

## 명령어
- 설치: `npm ci`
- 테스트(빠름, 수정할 때마다): `npm test -- --run`
- 테스트(파일 하나): `npm test -- --run path/to/file.test.ts`
- 린트·타입: `npm run lint && npm run typecheck`
- 로컬 실행: `npm run dev` (작업 확인용으로 켜지 말 것)

## 구조
- `src/` 앱 코드
- `tests/` 테스트, `src/` 경로를 그대로 따름
- 자동 생성 파일(직접 수정 금지): `dist/`, `*.gen.ts`
```

```markdown
## 규칙
- 작업에 필요한 최소한만 바꾼다. 관련 없는 코드는 리팩터링하지 않는다.
- 건드린 파일의 테스트를 돌린 뒤에만 "끝났다"고 말한다.
- 비밀 정보는 커밋하지 않는다. `.env*` 파일은 열지 않는다.
- 새 의존성은 추가하기 전에 물어본다.
- 테스트가 두 번 시도해도 안 고쳐지면 멈추고 시도한 내용을 보고한다.

## 스타일
- 포맷은 포매터가 정한다. 손으로 맞추지 않는다.

## 끝내기 전에
타입 검사, 린트, 바뀐 파일의 테스트를 돌리고 결과를 보고한다.
```

### 왜 이 규칙들이 효과가 있나

| 규칙 | 없으면 생기는 일 |
|---|---|
| "작업 확인용으로 dev 서버 켜지 말 것" | 끝나지 않는 프로세스를 띄워 놓고 기다림 |
| "파일 하나 테스트" 명령 | 수정할 때마다 전체 테스트를 돌려 수 분씩 낭비 |
| "두 번 실패하면 멈추고 보고" | 같은 시도를 반복하며 코드를 점점 망가뜨림 |
| "새 의존성은 물어보기" | 이미 있는 기능을 위해 라이브러리를 추가 |
| "끝내기 전에" 섹션 | "아마 될 겁니다"로 끝나고 실제 결과가 없음 |

### 폴더별 CLAUDE.md

모노레포나 큰 프로젝트라면 루트에는 공통 규칙만, 각 패키지 폴더에는 그 패키지의 명령어를 둡니다.

```
CLAUDE.md                # 전체 구조, 공통 규칙
apps/web/CLAUDE.md       # 웹 앱 명령어와 규칙
packages/ui/CLAUDE.md    # 공용 컴포넌트 규칙
```

하위 폴더 파일은 그 폴더에서 작업할 때만 읽히므로 루트 파일이 가벼워집니다.

## 스택별 CLAUDE.md 템플릿

범용 템플릿의 "명령어"와 "규칙" 부분만 아래로 바꾸면 됩니다.

### Next.js (App Router)

```markdown
## 명령어
- 타입 검사: `npx tsc --noEmit`
- 테스트 하나: `npx vitest run app/cart/cart.test.tsx`
- 린트: `npx next lint`
- 빌드(끝날 때 한 번): `npm run build`

## 규칙
- 기본은 서버 컴포넌트. 상태나 브라우저 API가 필요할 때만 "use client".
- 데이터 변경은 Server Action 또는 app/api 라우트에서만.
- 환경 변수 중 NEXT_PUBLIC_ 이 붙은 것만 브라우저에 노출된다. 비밀 값에 붙이지 않는다.
- 이미지는 next/image, 링크는 next/link.
```

### React + Vite

```markdown
## 명령어
- 타입 검사: `npx tsc --noEmit`
- 테스트 파일 하나: `npx vitest run src/components/Cart.test.tsx`
  (`vitest`만 치면 감시 모드로 끝나지 않는다)
- 린트: `npx eslint src --max-warnings=0`

## 규칙
- 데이터 요청은 src/api/ 의 훅으로만. 컴포넌트에서 fetch 직접 호출 금지.
- 테스트는 Testing Library, 클래스명이 아니라 역할(role)·라벨로 찾는다.
- 상태 관리·CSS 프레임워크·UI 키트는 묻고 나서 추가.
- any 금지. 타입 단언보다 좁히기.
```

### Python + FastAPI

```markdown
## 명령어
- 테스트 하나: `pytest tests/test_users.py -x -q`
- 타입: `mypy app`
- 린트·포맷: `ruff check . && ruff format .`
- 실행: `uvicorn app.main:app --reload` (확인용으로 켜지 말 것)

## 규칙
- 경로 함수는 얇게. 로직은 app/services/ 에.
- 요청·응답은 Pydantic 모델로. dict 그대로 반환하지 않는다.
- DB 세션은 의존성 주입(Depends)으로만.
- 새 패키지는 묻고 나서 `uv add` 로.
```

### Go

```markdown
## 명령어
- 빌드: `go build ./...`
- 테스트 함수 하나: `go test ./internal/store -run TestGetUser -v`
- 끝날 때 한 번: `go test -race ./...`
- 린트: `go vet ./... && golangci-lint run`

## 규칙
- 모든 에러 처리. 감싸서 반환: fmt.Errorf("load user %d: %w", id, err)
- 에러 비교는 errors.Is / errors.As. 메시지 문자열 비교 금지.
- I/O 하는 함수는 첫 인자가 context.Context. 구조체에 저장 금지.
- 테스트는 표 기반(table-driven) + t.Run.
- 의존성 추가는 묻고 나서. 표준 라이브러리 우선.
```

### Rust

```markdown
## 명령어
- 빠른 컴파일 확인: `cargo check --all-targets`
- 테스트 하나: `cargo test -p my_crate test_name`
- 린트: `cargo clippy --all-targets -- -D warnings`
- 포맷: `cargo fmt`

## 규칙
- 라이브러리 코드에 unwrap()/expect() 금지. thiserror로 타입 있는 에러 반환.
- 빌림(borrow) 우선. 컴파일러를 달래려고 .clone()을 넣었다면 이유를 보고.
- unsafe는 묻고 나서. 모든 unsafe 블록에 // SAFETY: 주석.
- 크레이트 추가는 묻고 나서. Cargo.lock 직접 수정 금지.
```

### 모노레포 (pnpm + Turborepo)

```markdown
## 명령어 (루트에서 실행)
- 패키지 하나 테스트: `pnpm --filter <패키지> test`
- 패키지와 그것에 의존하는 것 모두: `pnpm --filter "...<패키지>" test`
- 바뀐 것만 빌드: `pnpm turbo run build --filter="...[origin/main]"`

## 규칙
- 작업 대상 패키지 안에서만 수정. 다른 패키지를 바꿔야 하면 먼저 말한다.
- packages/* 를 바꾸면 그것을 쓰는 앱의 테스트도 돌린다.
- 공용 타입은 packages/types 에만. 앱에 복사하지 않는다.
```

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** 에는 이 페이지의 훅을 포함한 시험된 안전장치 훅 10종, 스택별 CLAUDE.md 템플릿 8종, 서브에이전트 12종, 설치 스크립트가 들어 있습니다(영문).

[영문 가이드 전체 보기](https://yeogreenji.github.io/claude-code-playbook/)

*Anthropic과 관계없는 비공식 가이드입니다. 2026년 12월 기준.*
