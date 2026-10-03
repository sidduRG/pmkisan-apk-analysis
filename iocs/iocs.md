# Indicators of compromise

| Type | Value |
|---|---|
| SHA-256 (original APK) | `42f2b2cd170b2bbc52fd8441101bd213c7c454c309fc1e6f4c47dd4a83f114c1` |
| SHA-256 (Stage 2 base.apk) | `1417aae00a527afeb6f6db9cb911efa19f467bcc58a96c14ead531966a503920` (verify before use) |
| SHA-256 (Stage 2 split_config.dex.apk) | `d7dd3eab86f23f0b91ac696ac4e8640d426d133ac7902d9072e1d481ed8eeb0b` (verify before use) |
| Certificate SHA-256 | `62:15:F0:0B:AA:4B:F1:8B:AB:57:92:FC:79:6B:FC:55:55:91:72:40:F1:4F:7C:7E:67:2D:95:68:88:D7:5C:96` |
| Certificate subject | `CN=editor`, serial `231bc320` |
| Package names | `com.xiaomi.service`, `com.ASD.pm.kisan` |
| Entry class | `wql.uwukhq.vdxhin.Uhczwv3z3okor1g` |
| Classes | `ApkInstallerManager`, `CommandService`, `SmsForwardingService`, `MyAccessService`, `FirebasePresenceManager` |
| Files in APK | `assets/wqb4jgq7wepct5j.dat`, `assets/README.txt`, `lib/*/libzntfeaoo.so` |
| Library strings | `Hello from Payload Native Core`, `com.ASD.pm.kisan`, `TracerPid`, `substrate` |
| Firebase database | withheld until the platform has acted |
| Telegram | `api.telegram.org/bot<token>` (token fetched from Firebase at run time) |
| Firebase paths | `user_data/<deviceId>`, `user_list`, `login`, `users/all_user` |
| Command fields | `command`, `phoneNumber`, `messageText`, `simSlot`, `targetDeviceId` |
