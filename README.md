# PM KISAN YOJNA.apk: analysis of an Android banking-trojan dropper

Static and offline analysis of a real two-stage Android trojan that spreads as a fake government scheme app through forwarded WhatsApp messages.

> **Educational and defensive use only.** This repository contains **no malware samples**, no decrypted payloads and no decryption key. It documents the method and the indicators of compromise (IOCs) so that others can detect the family.

## Summary

| | |
|---|---|
| Sample | `PM KISAN YOJNA.apk`, 7,578,619 bytes |
| SHA-256 | `42f2b2cd170b2bbc52fd8441101bd213c7c454c309fc1e6f4c47dd4a83f114c1` |
| Stage 1 | Dropper, package `com.xiaomi.service` (fake Xiaomi name) |
| Stage 2 | SMS and notification stealer, package `com.ASD.pm.kisan` |
| Command channel | Firebase Realtime Database (address withheld, see [iocs](iocs/iocs.md)) |
| Exfiltration | Telegram Bot API (token fetched from the database at run time) |
| Built with | Likely Sketchware (class names only, not proven) |

## What I found

1. **Anti-analysis:** the manifest, resources and bytecode are deliberately corrupted, so `aapt`, `apktool` and `jadx` fail. About 500 junk ZIP entries pad the file.
2. **Hidden payload:** `assets/wqb4jgq7wepct5j.dat` (5.7 MB) is decrypted by a native library using a repeating-key XOR. The result is a `SPKZ` header plus zlib data, which unpacks to an `SPK1` container holding 7 APKs (an Android split-APK bundle).
3. **Stage 2 capabilities:** SMS read, receive and send, call and phone-state access, boot persistence, and a remote command that makes the victim's phone send an SMS to any number with attacker-chosen text.
4. **Not proven:** camera or microphone access (no such permission), Accessibility abuse (a class named `MyAccessService` exists), and the WhatsApp spreading code (not located).

Full details are in [docs/ANALYSIS.md](docs/ANALYSIS.md).

## Method in one line

`hash and triage` -> `permissions and certificate` -> `native library: strings, readelf, objdump` -> `XOR decrypt` -> `zlib decompress` -> `split SPK1 container` -> `read Stage 2 manifest and decompiled code` -> `IOCs`

The scripts used for the offline decryption steps are in [scripts/](scripts/). They take the key as an argument, and the key is not published.

## Lab setup

- Parrot Linux VM (analysis) and a Windows host
- Android Studio emulator (Android 12, Google APIs image, no Play Store), airplane mode, no accounts, clean snapshot
- The sample was never run against live attacker servers, and the attacker's Firebase and Telegram services were never contacted

## Tools

`sha256sum`, `aapt`, `apktool`, `jadx`, Androguard, `readelf`, `objdump`, `strings`, `xxd`, `keytool`, `adb`, Python 3

## Repository layout

```
README.md          this file
docs/ANALYSIS.md   technical write-up
iocs/iocs.md       hashes, package names, strings
scripts/           offline decryption and unpacking helpers
yara/              YARA detection rules (pmkisan.yar)
```

## Responsible disclosure

The sample was obtained through a cyber police station and analysed with permission. Indicators that identify live attacker infrastructure are withheld until the relevant platforms have acted. Never access the attacker's database or bot yourself: it is unauthorized access to a criminal system and contains victims' private data.

## Author

Siddanagouda ([@sidduRG](https://github.com/sidduRG)), B.Tech CSE (Cybersecurity)
