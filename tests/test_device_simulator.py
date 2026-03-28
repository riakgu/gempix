from gempix.device_simulator.profile import DeviceProfile

def test_device_profile_creation():
    profile = DeviceProfile(imei="123456789012345", android_id="abc123def456", user_agent="Mozilla/5.0", device_fingerprint="foo", chrome_version="125")
    assert profile.imei == "123456789012345"
