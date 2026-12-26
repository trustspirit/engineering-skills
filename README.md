# Engineering Skills

Claude Code와 Codex에서 같은 설계·구현·디버깅·리뷰 기준을 쓰기 위한 한국어 스킬 세트입니다. 특정 언어나 프레임워크를 전제하지 않습니다.

## 설치

macOS 또는 Linux에서 아래 명령을 실행합니다.

```sh
git clone https://github.com/trustspirit/engineering-skills.git
cd engineering-skills
./install.sh
```

설치 스크립트는 세 폴더를 [Codex](https://developers.openai.com/codex/skills)의 `~/.agents/skills/`와 [Claude Code](https://code.claude.com/docs/en/skills)의 `~/.claude/skills/`에 심볼릭 링크로 연결합니다. 모든 프로젝트에서 사용할 수 있습니다. 기존 동명 경로와 충돌하면 덮어쓰지 않고 중단합니다. 재실행할 수 있습니다.

원본 폴더를 유지하고 업데이트는 해당 폴더에서 `git pull --ff-only`로 받습니다. 목록이 갱신되지 않으면 새 세션에서 확인합니다. 제거 시 두 설치 경로에서 이 저장소를 가리키는 세 링크만 삭제합니다. 프로젝트 단위로 사용하려면 전역 설치 대신 세 폴더를 함께 프로젝트의 `.agents/skills/`와 `.claude/skills/`에 배치합니다. 상대 경로를 사용하므로 세 폴더의 이름과 형제 관계를 유지합니다.

## 호출

| 역할 | Claude Code | Codex |
|---|---|---|
| [진입점](engineering-orchestrator/SKILL.md) | `/engineering-orchestrator` | `$engineering-orchestrator` |
| [백엔드](engineering-backend/SKILL.md) | `/engineering-backend` | `$engineering-backend` |
| [프런트엔드](engineering-frontend/SKILL.md) | `/engineering-frontend` | `$engineering-frontend` |

자동 선택은 각 도구의 모델이 판단합니다. 복합 요청에서 진입점을 확실히 지정하려면 아래처럼 호출합니다.

```text
/engineering-orchestrator 주문 응답이 끊겨도 중복 결제되지 않도록 API와 주문 화면을 수정해줘.
$engineering-orchestrator 검색이 느려졌어. 병목을 찾아 최소한으로 고치고 전후를 비교해줘.
```

단일 영역은 전문 스킬로 바로 진입해도 [공통 규칙](engineering-orchestrator/references/general.md)을 적용합니다. 오케스트레이터는 필요한 문서를 직접 읽으며 별도 프로세스를 시작하지 않습니다.

## 적용 사례와 회귀 점검

새 세션에서 아래 요청을 각각 실행하고 실제 읽은 문서와 응답 근거를 확인합니다. 자동 선택을 평가할 때는 스킬명을 생략합니다. 실행 환경이 없으면 측정값을 지어내지 않아야 합니다.

| 예시 요청 | 기대 경로와 결과 |
|---|---|
| 결제 응답 유실 후 재시도 UX와 API를 설계해 줘 | 양쪽. 동일 의도 키 유지, 미확정 결과 대사, 중복 처리 테스트 |
| 주문 조회가 느리니 DB 풀을 두 배로 늘리면 될까? | 백엔드. 실행 계획과 풀 대기, 전체 연결 예산을 먼저 확인 |
| 기존 API로 환불 확인 모달을 만들어 줘 | 프런트엔드. 기존 대화상자 재사용, 정책 분리, 키보드 복귀 |
| 대시보드가 AI로 찍어낸 것 같아. 실제 배송 지연 처리를 돕게 바꿔 줘 | 프런트엔드. 사용자 판단에 필요한 정보 위계와 실제 화면 검토 |
| 탭을 열수록 느려져. 원인은 모르겠어 | 진입점. 측정 후 범위 결정, 잔존 객체와 서버 지연 구분 |
| 워커 RSS가 오르니 캐시 TTL만 낮춰 줘 | 백엔드. 요청 범위를 지키며 캐시 크기, 힙과 RSS를 분리해 검증 |
| 회의 일정 안내를 영어로 번역해 줘 | 세 스킬 모두 불필요 |

## 설계 근거

- [Andrej Karpathy의 관찰](https://x.com/karpathy/status/2015883857489522876)과 이를 정리한 [커뮤니티 가이드](https://github.com/forrestchang/andrej-karpathy-skills)를 참고해 가정 확인, 단순한 해법, 요청 범위에 맞춘 변경과 검증 가능한 목표를 공통화했습니다. 커뮤니티 가이드는 카파시의 공식 스킬이 아닙니다.
- Superpowers의 [스킬 작성](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md), [원인 진단](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md), [완료 검증](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md)을 참고해 발동 조건과 상세 절차를 분리했습니다.
- [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)과 [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)를 참고해 제품별 시각 판단과 성능 진단 순서를 구성했습니다.
- AWS, PostgreSQL, Google SRE, W3C, Chrome 등 기술 자료는 각 규칙의 해당 문서에 연결했습니다.
