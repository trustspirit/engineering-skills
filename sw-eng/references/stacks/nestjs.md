# NestJS

- Export only providers that consumers require. Examine use-case ownership and dependency direction before introducing circular references. Share domain behavior across HTTP, message and job handlers while validating each transport and its acknowledgment semantics.
- Translate requests in controllers. Enforce object authorization and transactions at the use-case boundary. Keep user and tenant data out of shared provider fields. Check propagation and allocation costs of request scope.
- Test malformed input, concurrent tenants and error mapping with the actual adapter and global settings. Measure event loop delay under CPU-heavy work.

Check Node, Nest packages and adapter compatibility against [modules](https://docs.nestjs.com/modules), [injection scopes](https://docs.nestjs.com/fundamentals/injection-scopes) and the [migration guide](https://docs.nestjs.com/migration-guide). The [official documentation repository](https://github.com/nestjs/docs.nestjs.com) is a fallback.
