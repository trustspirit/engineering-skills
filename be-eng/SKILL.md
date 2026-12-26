---
name: be-eng
description: Design, implement, debug and review server APIs, data models, database configuration, migrations, transactions, idempotency, queues, server performance and memory. NestJS, Spring Boot, Java, Kotlin, Firebase, GCP, Cloudflare 백엔드 설계, 멱등성, DB 쿼리 최적화, 서버 메모리 누수에 사용한다.
---

# 백엔드

직접 진입해도 [공통 규칙](../sw-eng/references/general.md)을 적용한다. 관련 항목을 모두 읽는다.

- 기술별 동작·설정 판단 → [스택 선택 및 공식 문서](../sw-eng/references/stacks.md)에서 해당 기술만 확인한다.
- 쓰기, 재시도, 웹훅, 비동기 전송 → [멱등성과 장애 복구](references/idempotency.md)
- 스키마, 정합성, 쿼리, 마이그레이션, DB 설정 → [데이터 설계](references/database.md)
- 처리량, 메모리, 대량 작업, 캐시, 연결 풀 → [서버 자원](references/runtime.md)과 [측정](../sw-eng/references/performance.md)
- 화면 동작도 바뀌면 [프런트엔드](../fe-eng/SKILL.md)를 한 번만 추가한다.

## 경계와 계약

1. 핵심 유스케이스에서 누가 무엇을 어떤 상태에서 바꿀 수 있는지 정한다. 데이터의 쓰기 책임을 한 모듈에 두고 같은 트랜잭션이 필요한 규칙을 함께 둔다. 독립 배포·격리의 이득과 분산 정합성 비용을 비교한 후 서비스 분리를 결정한다.
2. 전송 계층에서 형식, 크기, 범위와 허용 필드를 검증한다. 서버의 신뢰된 주체로 테넌트와 대상별 권한을 매 요청 확인한다. 조회·일괄 처리·캐시 적중·재전송도 포함한다. 쿼리는 매개변수화하고 정렬 필드 등 식별자는 허용 목록으로 제한한다.
3. 유스케이스가 트랜잭션과 실패 경계를 소유한다. 도메인 규칙이 HTTP나 ORM 타입에 묶이지 않게 한다. 응답 필드를 명시하고 오류를 안정적인 코드, 재시도 가능 여부, 안전한 설명으로 제공한다.
4. 요청부터 작업 완료까지 식별자를 전파한다. 오류율, 지연, 의존성 실패와 적체를 관측한다. 로그에 비밀·원문 개인정보를 남기지 않고 메트릭 라벨의 종류를 제한한다.
5. 성공 외에 타 테넌트 접근, 오래된 상태로 갱신, 의존성 시간 초과 등 해당 위험을 검증한다. 저장 결과와 외부 효과까지 확인한다.

참고 [Azure 도메인 경계 분석](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis)
