# Google Cloud

- 배포 주체, 런타임 서비스 계정, 최종 사용자의 권한을 분리한다. 서비스별 최소 권한을 적용하고 프로젝트·리전·네트워크 경계를 따라 데이터 위치와 전송 비용을 확인한다.
- Cloud Run 등 자동 확장 환경에서는 인스턴스 동시성, 최대 인스턴스, 프로세스별 풀과 하위 DB 한도를 함께 산정한다. 배포 중 리비전 중첩, 콜드 스타트, 요청 종료와 메모리 피크를 포함한다. 인스턴스 로컬 상태에 내구성을 의존하지 않는다.
- Pub/Sub 등 비동기 경로는 실제 구독의 전달 방식, 승인 기한, 재전송·격리 설정을 확인한다. 느린 소비자, 중복 메시지와 하위 시스템 포화에서 처리량·적체·비용을 검증한다.

[아키텍처 프레임워크](https://cloud.google.com/architecture/framework), [Cloud Run 동시성](https://cloud.google.com/run/docs/about-concurrency), [IAM](https://cloud.google.com/iam/docs/overview), [제품별 변경 내역](https://docs.cloud.google.com/release-notes)에서 출발해 실제 서비스의 리전별 제한과 가격표를 확인한다.
