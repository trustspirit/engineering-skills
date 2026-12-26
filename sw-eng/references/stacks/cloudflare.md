# Cloudflare

- CDN·Pages·Workers 중 실제 실행 위치와 원본 서버의 책임을 정한다. 인증·개인화 응답은 공유 캐시에서 분리한다. 캐시 키, 무효화 범위와 원본 장애 시 오래된 응답을 허용할 조건을 정한다.
- Workers의 요청별 상태를 전역 가변 변수에 두지 않는다. 바인딩과 비밀을 환경별로 분리하고 본문 전체 복사, CPU 시간, 메모리와 하위 요청 수를 검토한다.
- KV의 최종 일관성을 고려해 즉시 전역 중복 방지가 필요한 쓰기에는 원자적 조정이 가능한 원본을 사용한다. Durable Objects를 검토한다면 객체 키별 직렬화 범위와 핫키 부하를 검증한다. 서로 다른 지역의 쓰기 직후 읽기와 사용자 간 캐시 격리를 테스트한다.

Wrangler 설정의 실제 배포 환경과 [호환 날짜·플래그](https://developers.cloudflare.com/workers/configuration/compatibility-dates/), [한도](https://developers.cloudflare.com/workers/platform/limits/), [KV](https://developers.cloudflare.com/kv/concepts/how-kv-works/), [Durable Objects](https://developers.cloudflare.com/durable-objects/), [변경 내역](https://developers.cloudflare.com/changelog/product/workers/)을 대조한다.
