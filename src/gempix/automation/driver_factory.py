from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from gempix import config
from gempix.device_simulator.profile import DeviceProfile
import logging

logger = logging.getLogger(__name__)

def create_driver(profile: DeviceProfile) -> webdriver.Chrome:
    options = Options()
    options.add_argument(f"--user-agent={profile.user_agent}")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    # We apply the same stealth flags as AutoPixel did
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    from gempix.device_simulator.constants import PIXEL_10_PRO_SPECS as SPECS
    options.add_argument(f"--window-size={SPECS['width']},{SPECS['height']}")
    
    mobile_emulation = {
        "deviceMetrics": {
            "width": SPECS["width"],
            "height": SPECS["height"],
            "pixelRatio": SPECS["pixel_ratio"],
            "mobile": True,
            "touch": True,
        },
        "userAgent": profile.user_agent,
    }
    options.add_experimental_option("mobileEmulation", mobile_emulation)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(config.IMPLICIT_WAIT)
    driver.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)

    try:
        driver.execute_cdp_cmd(
            "Page.addScriptToEvaluateOnNewDocument",
            {"source": profile.navigator_overrides_js()},
        )
        driver.execute_cdp_cmd(
            "Network.setExtraHTTPHeaders",
            {"headers": profile.as_headers()},
        )
        driver.execute_cdp_cmd(
            "Emulation.setTouchEmulationEnabled",
            {"enabled": True, "maxTouchPoints": SPECS["max_touch_points"]},
        )
        driver.execute_cdp_cmd(
            "Emulation.setTimezoneOverride",
            {"timezoneId": "America/Los_Angeles"},
        )
        driver.execute_cdp_cmd(
            "Emulation.setGeolocationOverride",
            {"latitude": 37.3861, "longitude": -122.0839, "accuracy": 100},
        )
    except Exception as exc:
        logger.warning(f"CDP override injection failed: {exc}")

    return driver
