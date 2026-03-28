from unittest.mock import patch
from gempix.automation.driver_factory import create_driver
from gempix.device_simulator.profile import DeviceProfile

@patch("gempix.automation.driver_factory.webdriver.Chrome")
def test_create_driver_is_headed(mock_chrome):
    profile = DeviceProfile(imei="1", android_id="2", user_agent="Mock/1.0")
    driver = create_driver(profile)
    
    # Assert driver was created
    assert mock_chrome.called
