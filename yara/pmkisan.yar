rule PMKisan_Shell_Specific
{
    meta:
        description = "Dropper shell of the PM KISAN banking trojan (specific file names)"
        author = "sidduRG"
        date = "2026-10-03"
        sha256 = "42f2b2cd170b2bbc52fd8441101bd213c7c454c309fc1e6f4c47dd4a83f114c1"
    strings:
        $payload = "assets/wqb4jgq7wepct5j.dat"
        $lib = "libzntfeaoo.so"
    condition:
        uint32(0) == 0x04034b50 and $payload and $lib
}

rule Generic_APK_Decoy_Entries
{
    meta:
        description = "Heuristic: APK padded with junk entries such as AndroidManifest.xml/..png"
        author = "sidduRG"
        date = "2026-10-03"
    strings:
        $d1 = "AndroidManifest.xml/"
        $d2 = "resources.arsc/"
        $d3 = "classes.dex/"
    condition:
        uint32(0) == 0x04034b50 and (#d1 + #d2 + #d3) > 20
}

rule PMKisan_Stage2_Container
{
    meta:
        description = "Decrypted Stage 2 bundle: SPK1 header followed by base.apk"
        author = "sidduRG"
        date = "2026-10-03"
    strings:
        $first = "base.apk"
    condition:
        uint32(0) == 0x314b5053 and $first at 10
}

rule PMKisan_Stage2_Dex
{
    meta:
        description = "Extracted DEX of the Stage 2 spyware (command and Telegram code)"
        author = "sidduRG"
        date = "2026-10-03"
    strings:
        $s1 = "bot_token"
        $s2 = "chat_id"
        $s3 = "users/all_user"
        $s4 = "targetDeviceId"
        $s5 = "SmsForwardingService"
        $s6 = "api.telegram.org/bot"
    condition:
        uint32(0) == 0x0a786564 and 4 of them
}
