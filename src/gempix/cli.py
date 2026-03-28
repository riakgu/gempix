import sys
import time
import logging
from gempix import config
from gempix.device_simulator.factory import create_device_profile
from gempix.automation.driver_factory import create_driver

def main():
    logging.basicConfig(
        level=getattr(logging, config.LOG_LEVEL, logging.INFO),
        format=config.LOG_FORMAT,
        force=True
    )
    logger = logging.getLogger("gempix")
    
    logger.info("🚀 Starting Gempix Local Rewrite with Advanced Spoofing...")
    
    logger.info("⚙️ Generating mathematically valid Pixel 10 Pro profile...")
    profile = create_device_profile()
    
    logger.info("📱 Emulating: %s (Android %s)", profile.model, profile.android_version)
    logger.info("   IMEI: %s | Build: %s", profile.imei, profile.build_id)
    
    logger.info("⏳ Launching Chrome...")
    try:
        driver = create_driver(profile)
        driver.get(config.SIGN_IN_URL)
        
        logger.info("=" * 50)
        logger.info("🛑 ACTION REQUIRED: Please log in using the opened Chrome browser.")
        logger.info("Auto-detecting successful login... Please complete all 2FA challenges.")
        logger.info("=" * 50)
        
        # Check URL loop instead of manual pause
        while True:
            try:
                url = driver.current_url
                if "myaccount.google.com" in url or "myactivity.google.com" in url or "accounts.google.com/ManageAccount" in url:
                    logger.info("🔓 Successful login detected based on Google dashboard routing!")
                    break
                time.sleep(2)
            except Exception:
                time.sleep(2)
        
        logger.info("🔍 Scanning Google One for Gemini Pro offer...")
        from gempix.automation.offer_scanner import navigate_google_one
        
        link = navigate_google_one(driver)
        if link:
            logger.info("🎉 [SUCCESS] Promo Link Found: \n🔗 %s", link)
        else:
            logger.error("❌ [NOT ELIGIBLE] Could not find the Google One Gemini Pro offer link.")
            
        input("👉 Press ENTER to close driver and exit...")
        driver.quit()
        logger.info("Gracefully exited.")
    except Exception as e:
        logger.error("❌ Error: %s", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
