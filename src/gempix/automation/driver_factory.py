from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from gempix.device_simulator.profile import DeviceProfile

def create_driver(profile: DeviceProfile) -> webdriver.Chrome:
    options = Options()
    # Explicitly DO NOT ADD "--headless"
    options.add_argument(f"user-agent={profile.user_agent}")
    options.add_argument("--disable-blink-features=AutomationControlled")
    return webdriver.Chrome(options=options)
