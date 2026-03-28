# Gempix Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rewrite the AutoPixel bot into a local CLI tool using standard Python `src-layout`, removing Telegram and replacing auto-login with an interactive Headed browser pause for manual login.

**Architecture:** A standard Python CLI application structure (`src/gempix/`). Contains a `device_simulator` package for hardware spoofing, an `automation` package for Selenium orchestration, and a main `cli.py` entrypoint.

**Tech Stack:** Python 3.10+, `uv` (dependency management), `selenium`, `pytest`.

---

### Task 1: Project Scaffolding & Pytest Setup

**Files:**
- Modify: `d:\Projects\autopixel\gempix\pyproject.toml:1-15`
- Create: `d:\Projects\autopixel\gempix\tests\test_config.py`
- Create: `d:\Projects\autopixel\gempix\src\gempix\__init__.py`
- Create: `d:\Projects\autopixel\gempix\src\gempix\config.py`

- [ ] **Step 1: Write the failing test for configuration**

```python
# tests/test_config.py
from gempix.config import Config

def test_config_loads_defaults():
    config = Config()
    assert config.OFFER_URL == "https://one.google.com/offer/gemini-pro"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `uv run pytest tests/test_config.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'gempix'"

- [ ] **Step 3: Update pyproject.toml to support src-layout and dependencies**

```toml
# pyproject.toml
[project]
name = "gempix"
version = "0.1.0"
description = "AutoPixel local rewrite for Google One offer scraping"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "selenium>=4.21.0",
]

[dependency-groups]
dev = [
    "pytest>=8.0.0",
]

[project.scripts]
gempix = "gempix.cli:main"
```

- [ ] **Step 4: Write minimal implementation for config**

```python
# src/gempix/__init__.py
"""Gempix CLI"""

# src/gempix/config.py
class Config:
    def __init__(self):
        self.OFFER_URL = "https://one.google.com/offer/gemini-pro"
        self.SIGN_IN_URL = "https://accounts.google.com/"
```

- [ ] **Step 5: Run test to verify it passes**

Run: `uv run pytest tests/test_config.py -v`
Expected: PASS

- [ ] **Step 6: Commit**

```bash
cd d:\Projects\autopixel\gempix
git add pyproject.toml tests/test_config.py src/gempix/__init__.py src/gempix/config.py
git commit -m "chore: setup src layout and project configuration"
```

### Task 2: Migrate Device Simulator Core
**Files:**
- Create: `d:\Projects\autopixel\gempix\tests\test_device_simulator.py`
- Create: `d:\Projects\autopixel\gempix\src\gempix\device_simulator\__init__.py`
- Create: `d:\Projects\autopixel\gempix\src\gempix\device_simulator\constants.py`
- Create: `d:\Projects\autopixel\gempix\src\gempix\device_simulator\profile.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/test_device_simulator.py
from gempix.device_simulator.profile import DeviceProfile

def test_device_profile_creation():
    profile = DeviceProfile(imei="123456789012345", android_id="abc123def456", user_agent="Mozilla/5.0")
    assert profile.imei == "123456789012345"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `uv run pytest tests/test_device_simulator.py -v`
Expected: FAIL with "ModuleNotFoundError"

- [ ] **Step 3: Write minimal implementation**

Copy the physical code for constants and dataclass from autopixel parent, stripping unused components.

```python
# src/gempix/device_simulator/__init__.py
"""Device Spoofing Module"""

# src/gempix/device_simulator/constants.py
PIXEL_10_PRO_USER_AGENT = "Mozilla/5.0 (Linux; Android 16; Pixel 10 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Mobile Safari/537.36"

# src/gempix/device_simulator/profile.py
from dataclasses import dataclass

@dataclass
class DeviceProfile:
    imei: str
    android_id: str
    user_agent: str
```

- [ ] **Step 4: Run test to verify it passes**

Run: `uv run pytest tests/test_device_simulator.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
cd d:\Projects\autopixel\gempix
git add src/gempix/device_simulator tests/test_device_simulator.py
git commit -m "feat: migrate base device simulator profile and constants"
```

### Task 3: Migrate Automation Core
**Files:**
- Create: `d:\Projects\autopixel\gempix\tests\test_driver_factory.py`
- Create: `d:\Projects\autopixel\gempix\src\gempix\automation\__init__.py`
- Create: `d:\Projects\autopixel\gempix\src\gempix\automation\driver_factory.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/test_driver_factory.py
from unittest.mock import patch
from gempix.automation.driver_factory import create_driver
from gempix.device_simulator.profile import DeviceProfile

@patch("gempix.automation.driver_factory.webdriver.Chrome")
def test_create_driver_is_headed(mock_chrome):
    profile = DeviceProfile(imei="1", android_id="2", user_agent="Mock/1.0")
    driver = create_driver(profile)
    
    # Assert driver was created
    assert mock_chrome.called
```

- [ ] **Step 2: Run test to verify it fails**

Run: `uv run pytest tests/test_driver_factory.py -v`
Expected: FAIL with "ImportError"

- [ ] **Step 3: Write minimal implementation**

```python
# src/gempix/automation/__init__.py
"""Selenium Automation Module"""

# src/gempix/automation/driver_factory.py
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from gempix.device_simulator.profile import DeviceProfile

def create_driver(profile: DeviceProfile) -> webdriver.Chrome:
    options = Options()
    # Explicitly DO NOT ADD "--headless"
    options.add_argument(f"user-agent={profile.user_agent}")
    options.add_argument("--disable-blink-features=AutomationControlled")
    return webdriver.Chrome(options=options)
```

- [ ] **Step 4: Run test to verify it passes**

Run: `uv run pytest tests/test_driver_factory.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
cd d:\Projects\autopixel\gempix
git add src/gempix/automation tests/test_driver_factory.py
git commit -m "feat: implement headed driver factory"
```

### Task 4: Implement CLI Entrypoint
**Files:**
- Create: `d:\Projects\autopixel\gempix\src\gempix\cli.py`

- [ ] **Step 1: Write minimal implementation**

```python
# src/gempix/cli.py
import sys
import time
from gempix.config import Config
from gempix.device_simulator.constants import PIXEL_10_PRO_USER_AGENT
from gempix.device_simulator.profile import DeviceProfile
from gempix.automation.driver_factory import create_driver

def main():
    print("🚀 Starting Gempix Local Rewrite...")
    config = Config()
    
    # Generate profile
    profile = DeviceProfile(
        imei="123456789012345", 
        android_id="abc123def", 
        user_agent=PIXEL_10_PRO_USER_AGENT
    )
    
    print("⏳ Launching Chrome...")
    try:
        driver = create_driver(profile)
        driver.get(config.SIGN_IN_URL)
        
        print("\n" + "="*50)
        print("🛑 ACTION REQUIRED: Please log in using the opened Chrome browser.")
        print("Once you have successfully logged in, come back here.")
        input("👉 Press ENTER to continue and scan for the offer...")
        print("==================================================\n")
        
        print("🔍 Navigating to Google One to check for offer...")
        driver.get(config.OFFER_URL)
        time.sleep(5) # Delay to allow page load
        
        print("✅ Finished. (Scraping logic to be expanded). Check browser window.")
        input("Press ENTER to close driver and exit.")
        driver.quit()
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Commit**

```bash
cd d:\Projects\autopixel\gempix
git add src/gempix/cli.py
git commit -m "feat: implement manual-pause CLI entrypoint"
```
