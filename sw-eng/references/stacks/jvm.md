# Java, Kotlin and Spring Boot

- Compare the build JDK, compilation target, deployed JVM and resolved dependencies. Expose narrow feature APIs and separate persistence lifetimes from public response fields.
- In Spring, check scanning boundaries and actual bean wiring. Align transactions with business operations. For proxy-based transactions, verify self-invocation, exception rollback rules and asynchronous boundaries with real beans and a database. Test-managed rollback can hide commit failures.
- In Java, identify executor ownership, cancellation, interruption and closeable resources. In Kotlin, check nullability at Java boundaries, proxy class openness and coroutine lifetime. Propagate cancellation.
- Check MVC or WebFlux together with JDBC or reactive drivers. Coroutines and virtual threads still share finite database connections. Isolate blocking I/O from event loops. Include off-heap buffers, thread stacks and container limits in memory analysis.

Consult [Java SE versions](https://docs.oracle.com/en/java/javase/index.html), [Spring Boot](https://docs.spring.io/spring-boot/reference/), [transactions](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html), [Kotlin support](https://docs.spring.io/spring-boot/reference/features/kotlin.html) and [coroutine cancellation](https://kotlinlang.org/docs/coroutines-tutorial-cancel-coroutines.html) as applicable.
