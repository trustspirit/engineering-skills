---
name: fe-eng
description: Use for web UI architecture, component reuse, design systems, responsive layouts, accessible interactions, client state, rendering performance or browser leaks. React, Next.js 프런트엔드 구현·리뷰, 공통 컴포넌트 설계, AI 티 나는 화면 개선과 브라우저 최적화에 사용한다.
---

# 프런트엔드

직접 진입해도 [공통 규칙](../sw-eng/references/general.md)을 적용한다. 변경 범위에 해당하는 문서를 읽는다.

- 기술별 동작·설정 판단 → [스택 선택 및 공식 문서](../sw-eng/references/stacks.md)에서 해당 기술만 확인한다.
- 컴포넌트·상태·데이터 흐름 → [구성 및 재사용](references/components.md)
- 화면·상호작용·디자인 리뷰 → [시각 설계와 접근성](references/design.md)
- 초기 로딩·대량 목록·반응성·메모리 → [브라우저 성능](references/runtime.md)과 [측정](../sw-eng/references/performance.md)
- 서버 계약이나 저장 동작도 바뀌면 [백엔드](../be-eng/SKILL.md)를 한 번만 추가한다.

핵심 사용자가 화면에서 내릴 결정과 다음 행동을 정한다. 기존 화면, 토큰, 공통 컴포넌트, 스토리와 테스트를 먼저 찾는다. 실제 데이터와 가장 까다로운 상태로 배치를 검토한다. 화면 변경은 가능하면 실행한 브라우저에서 좁은 폭과 넓은 폭, 키보드 흐름과 실패 복구를 확인한다. 스크린샷 검토와 기능 검증 결과를 구분한다.
