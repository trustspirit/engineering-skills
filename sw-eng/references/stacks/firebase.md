# Firebase

- Distinguish direct client SDK access from trusted Admin access. Firestore server libraries bypass Security Rules. Verify IAM and server-side user authorization separately. Test client queries against Rules. Check each Firebase product's own access model.
- Shape Firestore documents around queries and atomic updates. Check unbounded arrays, concentrated writes and index growth. Keep payments and notifications out of retryable transaction callbacks. Protect triggers against duplicate events and self-triggering loops.
- Release listeners on screen or account changes. Distinguish offline pending writes from server confirmation and check reconnect read costs. Test anonymous, cross-user and authorized requests in emulators. Verify deployed IAM separately.

Check [SDK releases](https://firebase.google.com/support/releases), [Firestore access](https://firebase.google.com/docs/firestore/security/get-started), [transactions](https://firebase.google.com/docs/firestore/manage-data/transactions) and [emulators](https://firebase.google.com/docs/emulator-suite).
