# Diagnosis and regression prevention

1. Separate expected and observed behavior. Capture the smallest reproduction, environment and recent changes. Record timing, ordering and load for intermittent failures.
2. Trace one request across boundaries. Compare inputs and outputs with a working example and locate the first divergence. For duplicate orders, distinguish UI rows, response IDs, database records and payment events.
3. State one hypothesis and an observation that would disprove it. Change one variable at a time. Revisit the evidence when a hypothesis fails.
4. Where practical, verify that a regression test fails for the intended reason before applying a minimal fix. Rerun it alongside adjacent paths and contract tests. Avoid hiding failures with extra sleeps or removed assertions.
5. When reproduction fails, identify the uncertain boundary and the next observation needed. Distinguish emergency mitigation from a verified fix.
