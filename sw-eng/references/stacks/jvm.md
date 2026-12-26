# Java·Kotlin과 Spring Boot

- 빌드 도구의 JDK, 컴파일 대상, 배포 JVM, 의존성 관리와 실제 해석된 버전을 비교한다. 기능 단위로 공개 API를 좁히고 영속 객체와 외부 응답의 수명·노출 범위를 분리한다.
- Spring에서는 컴포넌트 탐색 범위와 실제 빈 연결을 확인한다. 트랜잭션은 업무 단위에 맞춘다. 프록시 방식이면 자기 호출, 예외별 롤백 정책과 비동기 경계에서 기대한 트랜잭션이 적용되는지 실제 빈과 DB로 검증한다. 테스트 자체의 자동 롤백이 커밋 오류를 가리지 않게 한다.
- Java에서는 작업 실행기, 취소·중단, 닫아야 하는 자원의 소유권을 확인한다. Kotlin은 Java 경계의 null 처리, 프록시 대상 클래스의 개방 설정과 코루틴 수명을 확인한다. 요청 취소를 삼키지 않는다.
- MVC·WebFlux와 JDBC·리액티브 드라이버의 조합을 확인한다. suspend나 가상 스레드만으로 DB 연결 한도가 늘지 않는다. 블로킹 I/O를 이벤트 루프와 분리하고 힙 외 버퍼, 스레드 스택과 컨테이너 메모리도 비교한다.

공식 확인은 [Java SE 버전](https://docs.oracle.com/en/java/javase/index.html), [Spring Boot](https://docs.spring.io/spring-boot/reference/), [트랜잭션](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html), [Kotlin 지원](https://docs.spring.io/spring-boot/reference/features/kotlin.html), [코루틴 취소](https://kotlinlang.org/docs/coroutines-tutorial-cancel-coroutines.html) 중 해당 조합에 한정한다.
