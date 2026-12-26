# Firebase

- Web·모바일 SDK의 직접 접근과 신뢰된 서버의 Admin 접근을 구분한다. Firestore 서버 SDK는 Security Rules를 우회하므로 IAM과 서버 측 사용자별 인가를 검증한다. 클라이언트 경로는 Rules와 실제 쿼리를 함께 테스트한다. 다른 Firebase 제품에는 해당 제품의 권한 모델을 확인한다.
- Firestore 문서는 조회 패턴과 원자적 갱신 범위로 나눈다. 무한 배열과 집중 쓰기, 인덱스 증가를 확인한다. 재실행 가능한 트랜잭션 콜백에서 결제·알림을 발송하지 않는다. 트리거의 중복 실행과 자기 재호출을 방지한다.
- 실시간 구독은 화면과 계정 수명에 맞춰 해제한다. 오프라인 쓰기와 서버 확정 상태를 구분하고 재연결 시 읽기 비용을 확인한다. 에뮬레이터에서 미인증·타 사용자·정상 사용자를 비교하고 실제 IAM 검증과 구분한다.

공식 확인 대상은 [SDK 릴리스](https://firebase.google.com/support/releases), [Firestore 권한](https://firebase.google.com/docs/firestore/security/get-started), [트랜잭션](https://firebase.google.com/docs/firestore/manage-data/transactions), [에뮬레이터](https://firebase.google.com/docs/emulator-suite)다.
