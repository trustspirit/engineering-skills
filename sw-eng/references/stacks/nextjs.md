# Next.js

- 대상 경로가 App Router인지 Pages Router인지 확인한다. 두 방식이 공존할 수 있다. 렌더링 위치, 데이터 로딩, 변경 요청과 배포 런타임을 경로별로 판단한다. 정적 내보내기나 플랫폼 어댑터의 제약도 확인한다.
- App Router에서는 브라우저 API와 상호작용이 필요한 경계만 클라이언트로 이동한다. 서버 전용 모듈과 비밀을 클라이언트 의존성에서 제외한다. 전달할 데이터는 필요한 필드로 제한한다. Pages Router에는 해당 버전의 페이지 데이터 로딩 계약을 적용한다.
- Server Action, Route Handler, API Route는 외부에서 호출 가능한 진입점으로 취급한다. 권한·데이터 접근·쓰기 로직 변경은 [백엔드](../../../be-eng/SKILL.md)를, 컴포넌트 동작 변경은 [프런트엔드](../../../fe-eng/SKILL.md)를 함께 적용한다.
- 요청 내 중복 제거, 서버 데이터·렌더링 결과, CDN과 클라이언트 라우터 캐시의 범위와 무효화를 구분한다. 배포 빌드에서 사용자 전환, 변경 직후 조회, 뒤로 가기와 직접 새로고침을 비교한다. 캐시 기본값을 버전 간에 가정하지 않는다.

공식 확인은 [App Router](https://nextjs.org/docs/app/getting-started/server-and-client-components), [Pages Router](https://nextjs.org/docs/pages), [데이터 보안](https://nextjs.org/docs/app/guides/data-security), [업그레이드](https://nextjs.org/docs/app/guides/upgrading)에서 대상 버전과 라우터를 선택한다.
