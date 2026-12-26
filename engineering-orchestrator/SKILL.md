---
name: engineering-orchestrator
description: Entry point for software engineering across layers or with unclear ownership. Route architecture, implementation, debugging, reviews, memory and performance work. 풀스택 기능, API와 UI 연동, 병목 위치가 불명확한 성능·메모리 문제에 사용한다. 단일 영역은 해당 전문 스킬로 바로 진입할 수 있다.
---

# 엔지니어링 진입점

[공통 규칙](references/general.md)을 한 번 읽는다. 요청한 결과와 실제 코드 경계를 확인하고 아래 문서를 현재 스킬 폴더 기준으로 직접 읽어 적용한다. 별도 에이전트나 중첩 호출이 필요하지 않다. 전문 스킬에서 읽는 상대 경로는 그 문서 기준이다.

| 변경 또는 조사 대상 | 읽을 문서 |
|---|---|
| API, 권한, 도메인, DB, 워커, 서버 자원 | [백엔드](../engineering-backend/SKILL.md) |
| 화면, 상호작용, 컴포넌트, 클라이언트 상태, 브라우저 자원 | [프런트엔드](../engineering-frontend/SKILL.md) |
| 양쪽 계약이나 동작이 바뀜 | 위 두 문서 |
| 위치가 모호한 지연·메모리 증가 | [측정](references/performance.md)으로 구간을 나누고 증거가 있는 쪽부터 읽기 |

- 파일 확장자보다 책임을 본다. 같은 앱 안에서도 서버의 데이터 접근과 클라이언트 렌더링은 다르다. 기존 API를 그대로 소비하는 화면은 프런트만, 기존 클라이언트와 호환되는 쿼리 변경은 백엔드만 적용한다.
- 복합 작업은 요청 예시 하나로 입력, 권한, 성공·실패 응답, 재시도, 버전 호환을 먼저 맞춘다. 이어서 저장 결과부터 사용자 피드백까지 한 흐름을 구현하거나 검토한다. 느린 응답, 중복 전송, 응답 유실 중 해당하는 실패를 양쪽에서 확인한다.
- 조사 중 경계가 바뀌면 필요한 문서만 추가한다. 이미 적용한 문서는 재호출하지 않는다. 비개발 작업에는 적용하지 않는다. 결과는 하나로 통합한다.
