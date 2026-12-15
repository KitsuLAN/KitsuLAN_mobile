"""Fast checks for the initial Android OSS import. No SDK or network needed."""
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


files = set(git("ls-files").splitlines())
for path in ("LICENSE", "LICENSE-APPSTORE-EXCEPTION", "ios/Runner/Info.plist",
             "lib/core/push/unified_push/distributor_picker_sheet.dart"):
    require(path in files, f"Missing {path}")
for module in ("dart_sdk", "fluxer"):
    require(git("ls-files", "-s", module).startswith("160000 "), f"Missing gitlink {module}")
require("android/app/debug.keystore" not in files, "Do not ship the upstream debug key")
require(not any(f.startswith(".github/workflows/") for f in files), "Review CI before enabling it")
app = ROOT / "android/app"
gradle = (app / "build.gradle.kts").read_text()
require('applicationId = "io.github.kitsulan.mobile"' in gradle, "Unexpected application ID")
require('create("unifiedpush")' in gradle and "debug.keystore" not in gradle, "Check OSS flavor and signing")
android = "{http://schemas.android.com/apk/res/android}"
for flavor in ("main", "canary", "unifiedpush"):
    manifest = ET.parse(app / "src" / flavor / "AndroidManifest.xml")
    for data in manifest.iter("data"):
        require("fluxer" not in data.get(android + "host", "") and
                data.get(android + "scheme") != "fluxer", "Unexpected Fluxer link handler")
    if flavor == "unifiedpush":
        require(any(a.get(android + "name") == "org.unifiedpush.android.connector.PUSH_EVENT"
                    for a in manifest.iter("action")), "Missing UnifiedPush receiver")
service = (ROOT / "lib/core/push/services/unified_push_service.dart").read_text()
require("${endpoint.url}" not in service, "Do not log endpoint URLs")
print("KitsuLAN Mobile import checks passed")
