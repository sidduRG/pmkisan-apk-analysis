# Technical analysis

Status labels: **Confirmed** (seen directly), **Inferred** (reasoned from evidence), **Not found**.

## 1. Sample

| Field | Value |
|---|---|
| File | `PM KISAN YOJNA.apk` (7,578,619 bytes) |
| SHA-256 | `42f2b2cd170b2bbc52fd8441101bd213c7c454c309fc1e6f4c47dd4a83f114c1` |
| Package | `com.xiaomi.service` |
| Label | PM KISAN (visible icon) |
| Entry class | `wql.uwukhq.vdxhin.Uhczwv3z3okor1g` (resolved with `adb shell cmd package resolve-activity`) |
| Certificate | Self-signed `CN=editor`, serial `231bc320`, valid 2016-01-10 to 2115-12-17 |
| Cert SHA-256 | `62:15:F0:0B:AA:4B:F1:8B:AB:57:92:FC:79:6B:FC:55:55:91:72:40:F1:4F:7C:7E:67:2D:95:68:88:D7:5C:96` |

A VirusTotal hash search (no upload) returned no report.

## 2. Stage 1: the dropper

### Anti-analysis (Confirmed)

| Technique | Observation |
|---|---|
| Corrupted manifest | `aapt`: `BAD DEPTH in XMLBlock`; `jadx` produced an empty manifest; Android still installed it |
| Corrupted resources | `apktool`: could not decode `resources.arsc` |
| Corrupted bytecode | `jadx`: 25,439 errors; offsets such as 492,307,926 inside a 1,188,428-byte DEX; `baksmali` skipped classes (`Invalid element width`) |
| Decoy entries | About 500 junk ZIP entries, 544 in total |
| Signature | `keytool` reports a SHA-256 digest mismatch on a junk entry |
| Environment checks | Library strings `/proc/self/status`, `TracerPid`, `substrate`, `/proc/self/task/%s/comm` (**Inferred**: debugger and hooking checks, not verified at run time) |

### Dropper behaviour

Permissions: `REQUEST_INSTALL_PACKAGES`, `UPDATE_PACKAGES_WITHOUT_USER_ACTION`, `INTERNET`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`.

`lib/*/libzntfeaoo.so` exports `getSecretKey`, `getSKey`, `nativeXorChunk`, `getTargetPackage`, `nativeScanEnv`. Disassembling `nativeXorChunk` shows a repeating-key XOR loop (**Confirmed**). A README inside `assets/` mentions `update.apk` and looks like a builder-template leftover.

### Decryption chain (Confirmed, offline)

```
assets/wqb4jgq7wepct5j.dat   (about 5.7 MB)
  -> repeating-key XOR (key stored in the native library)
  -> "SPKZ" header + zlib stream
  -> decompressed: 14,684,533 bytes, "SPK1" container
  -> 7 APKs (parsed length equals file size)
```

### Dynamic result

On an Android 12 x86_64 emulator the shell installed but exited in about 0.3 seconds on every launch (`No implementation found for ...ApkInstallerManager.getSKey`). The Java side uses the package `wql.uwukhq.vdxhin` while most exported native functions use `iku.vxs.rueo`. Whether that is a packing fault or a trap is unknown. No network behaviour was observed.

## 3. Stage 2: the spyware

### Container

| # | Name | Size |
|---|---|---|
| 1 | base.apk (`com.ASD.pm.kisan`) | 2,233,716 B |
| 2 | split_config.dex.apk | 12,407,969 B |
| 3 | split_config.res.apk | 8,525 B |
| 4 to 7 | split_config.{arm64_v8a, armeabi_v7a, x86, x86_64}.apk | 8,525 B each |

### Permissions (Confirmed)

SMS: `READ_SMS`, `RECEIVE_SMS`, `SEND_SMS`. Calls and phone: `CALL_PHONE`, `MANAGE_ONGOING_CALLS`, `READ_CALL_LOG`, `READ_PHONE_STATE`, `READ_PHONE_NUMBERS`, `READ_PRIVILEGED_PHONE_STATE`. Persistence: `RECEIVE_BOOT_COMPLETED`, `FOREGROUND_SERVICE`, `SCHEDULE_EXACT_ALARM`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`. Network: `INTERNET`, `ACCESS_NETWORK_STATE`. No camera or microphone permission.

### Code findings (decompiled `classes85.dex`)

| Component | Finding |
|---|---|
| `CommandService` | Reads `command`, `phoneNumber`, `messageText`, `simSlot`, `targetDeviceId` from a per-device Firebase record, calls `sendSms(...)`, then deletes the command fields (**Confirmed**) |
| `MyAccessService` | Loads `bot_token` and `chat_id` from `users/all_user` and POSTs to `api.telegram.org/bot<token>/sendMessage` (**Confirmed**); what it sends and whether it is an `AccessibilityService` were not confirmed |
| `MainActivity`, `FirebasePresenceManager` | Register each device under `user_data/<deviceId>`, `user_list`, `login` (**Confirmed**) |
| `SmsReceiver`, `SMSFetcher`, `SMSWorker`, `SmsForwardingService` | SMS interception (names and manifest only) |
| `SketchwareUtil`, `SketchApplication`, `SketchLogger` | Sketchware-style class names (**Inferred**: kit-built) |

### Spreading

The file arrived as a forwarded WhatsApp message from an earlier victim. The code that automates the spreading was **not found** in the decompiled classes or in string and Androguard searches of the other DEX files.

## 4. Confirmed, inferred, not found

- **Confirmed:** two-stage structure, offline payload decryption, 7-APK container, SMS and call permissions, Firebase command record, remote SMS-sending command, command deletion, Telegram sending code with token fetched at run time.
- **Inferred:** Firebase is the main command channel and Telegram the exfiltration channel; the app was built with a kit.
- **Not found:** camera or microphone use, confirmed Accessibility abuse, WhatsApp spreading code, bot token and chat ID, attacker identity.

## 5. Limitations

No live traffic was captured, only one DEX file was fully decompiled, and several class roles come from names only.
