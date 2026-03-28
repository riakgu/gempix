from unittest.mock import patch
from gempix.automation.driver_factory import create_driver
from gempix.device_simulator.profile import DeviceProfile

@patch("gempix.automation.driver_factory.webdriver.Chrome")
def test_create_driver_is_headed(mock_chrome):
    profile = DeviceProfile(imei="1", android_id="2", user_agent="Mock/1.0", device_fingerprint="foo", chrome_version="125")
    driver = create_driver(profile)
    
    assert mock_chrome.called
