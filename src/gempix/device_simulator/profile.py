from dataclasses import dataclass

@dataclass
class DeviceProfile:
    imei: str
    android_id: str
    user_agent: str
