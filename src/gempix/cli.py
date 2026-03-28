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
