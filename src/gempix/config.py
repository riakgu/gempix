import os

DEVICE_MODEL = "Pixel 10 Pro"
DEVICE_BRAND = "google"
DEVICE_MANUFACTURER = "Google"
ANDROID_VERSION = "16"
ANDROID_SDK = "36"
BUILD_ID = "AP4A.250405.002"

def _detect_chrome_version() -> tuple[str, int]:
    import subprocess, shutil
    for binary in ("chromium", "chromium-browser", "google-chrome", "chrome"):
        path = shutil.which(binary)
        if not path: continue
        try:
            out = subprocess.check_output(
                [path, "--version"], stderr=subprocess.DEVNULL, timeout=5,
            ).decode().strip()
            parts = out.split()
            for part in parts:
                if "." in part and part[0].isdigit():
                    return part, int(part.split(".")[0])
        except Exception: continue
    return "124.0.6367.82", 124

CHROME_VERSION, CHROME_MAJOR_VERSION = _detect_chrome_version()

USER_AGENT_TEMPLATES = [
    (
        "Mozilla/5.0 (Linux; Android {android}; {model} Build/{build}; wv) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Version/4.0 Chrome/{chrome} Mobile Safari/537.36"
    ),
    (
        "Mozilla/5.0 (Linux; Android {android}; {model} Build/{build}) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/{chrome} Mobile Safari/537.36"
    ),
]

OFFER_URL = "https://one.google.com/offer/gemini-pro"
SIGN_IN_URL = "https://accounts.google.com/"
GOOGLE_ONE_URL = "https://one.google.com/"
GOOGLE_ONE_OFFERS_URL = "https://one.google.com/offers"
GEMINI_OFFER_KEYWORDS = ["gemini advanced", "gemini pro", "google one ai"]

IMPLICIT_WAIT = 10
PAGE_LOAD_TIMEOUT = 60
HEADLESS = False
