# NestJS

- 기능 모듈은 소비자가 필요한 provider만 내보낸다. 순환 의존은 유스케이스 소유권과 호출 방향부터 점검한다. HTTP, 메시지, 작업 핸들러는 같은 도메인 규칙을 호출하되 각 전송 경계의 검증과 승인 방식을 확인한다.
- 컨트롤러에서 요청을 변환하고 유스케이스에서 대상별 권한과 트랜잭션을 다룬다. 공유 provider에 요청별 사용자·테넌트 상태를 보관하지 않는다. 요청 범위 전파와 객체 할당 비용을 확인한다.
- 실제 어댑터와 전역 설정으로 잘못된 입력, 동시 테넌트 요청과 오류 매핑을 검증한다. CPU 집약 작업이 이벤트 루프를 막는지 측정한다.

공식 확인 대상은 Node, Nest 패키지와 HTTP 어댑터 호환성, [모듈](https://docs.nestjs.com/modules), [주입 범위](https://docs.nestjs.com/fundamentals/injection-scopes), [이전 가이드](https://docs.nestjs.com/migration-guide)다. 사이트 접근이 어려우면 [공식 문서 저장소](https://github.com/nestjs/docs.nestjs.com)에서 확인한다.
