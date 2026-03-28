import sys
import time
import logging
from gempix import config
from gempix.device_simulator.factory import create_device_profile
from gempix.automation.driver_factory import create_driver

def main():
    logging.basicConfig(
        level=getattr(logging, config.LOG_LEVEL, logging.INFO),
        format=config.LOG_FORMAT
    )
    logger = logging.getLogger(__name__)
    print("🚀 Starting Gempix Local Rewrite with Advanced Spoofing...")
    
    # Generate profile using advanced factory
    print("⚙️ Generating mathematically valid Pixel 10 Pro profile...")
    profile = create_device_profile()
    
    print(f"📱 Emulating: {profile.model} (Android {profile.android_version})")
    print(f"   IMEI: {profile.imei} | Build: {profile.build_id}")
    
    print("⏳ Launching Chrome...")
    try:
        driver = create_driver(profile)
        driver.get(config.SIGN_IN_URL)
        
        print("\n" + "="*50)
        print("🛑 ACTION REQUIRED: Please log in using the opened Chrome browser.")
        print("Once you have successfully logged in, come back here.")
        input("👉 Press ENTER to continue and scan for the offer...")
        print("==================================================\n")
        
        print("🔍 Scanning Google One for Gemini Pro offer...")
        from gempix.automation.offer_scanner import navigate_google_one
        
        link = navigate_google_one(driver)
        if link:
            print(f"\n🎉 [SUCCESS] Promo Link Found:\n🔗 {link}\n")
        else:
            print("\n❌ [NOT ELIGIBLE] Could not find the Google One Gemini Pro offer link.")
            
        input("Press ENTER to close driver and exit.")
        driver.quit()
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
