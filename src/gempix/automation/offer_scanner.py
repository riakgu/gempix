import logging
import time
from typing import Optional

from selenium import webdriver
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.common.by import By

from gempix import config

logger = logging.getLogger(__name__)

def is_correct_offer_url(url: str) -> bool:
    return bool(url) and "partner-eft-onboard" in url

def extract_payment_link(driver: webdriver.Chrome) -> Optional[str]:
    logger.info("Starting extraction of payment link from page DOM...")
    all_links = driver.find_elements(By.TAG_NAME, "a")
    logger.info("Found %d <a> tags on the page to analyze.", len(all_links))

    # Phase 1: Look for LOCKED link indicating an upgrade path
    for link in all_links:
        try:
            href = link.get_attribute("href") or ""
            if "LOCKED" in href and "BARD_ADVANCED" in href:
                logger.info("Detected LOCKED BARD_ADVANCED link. Attempting to click and resolve underlying URL...")
                old_url = driver.current_url
                driver.execute_script("arguments[0].click();", link)
                time.sleep(5)
                current_url = driver.current_url

                if is_correct_offer_url(current_url):
                    logger.info("Successfully resolved partner-eft-onboard URL via click.")
                    return current_url
                if "LOCKED" in current_url:
                    logger.warning("Still on LOCKED URL after click; offer is likely unavailable for this account.")
                    return None

                if current_url != old_url:
                    logger.info("URL changed after click. Re-scanning new page for offer links...")
                    new_links = driver.find_elements(By.TAG_NAME, "a")
                    for new_link in new_links:
                        try:
                            next_href = new_link.get_attribute("href") or ""
                            if is_correct_offer_url(next_href):
                                logger.info("Found correct offer url on the redirected page.")
                                return next_href
                        except Exception:
                            continue

                    if is_correct_offer_url(current_url):
                        return current_url
                    
                    logger.info("No valid offer link resolved from the redirect cascade.")
                return None
        except Exception as exc:
            logger.warning("Error interacting with LOCKED link: %s", exc)
            return None

    # Phase 2: Direct match by URL
    logger.info("Phase 2: Checking existing hrefs for direct 'partner-eft-onboard' match...")
    for link in all_links:
        try:
            href = link.get_attribute("href") or ""
            if is_correct_offer_url(href):
                logger.info("Direct offer URL match found.")
                return href
        except Exception:
            continue

    # Phase 3: Match by Text/Aria Keywords
    keywords = config.GEMINI_OFFER_KEYWORDS
    logger.info("Phase 3: Deep scanning textual/aria content against keyword list...")
    for link in all_links:
        try:
            text = (link.text + " " + (link.get_attribute("aria-label") or "")).lower()
            href = link.get_attribute("href") or ""
            if "LOCKED" in href:
                continue
            
            for keyword in keywords:
                if keyword in text:
                    logger.info("Detected keyword '%s' inside element text -> href: %s", keyword, href)
                    if is_correct_offer_url(href):
                        logger.info("Keyword match corresponds to a valid offer URL!")
                        return href
                    else:
                        logger.debug("Keyword matched, but the URL is not a valid offer endpoint.")
        except Exception:
            continue

    logger.info("Exhausted all links. No Gemini Pro offer link was detected on this page.")
    return None

def navigate_google_one(driver: webdriver.Chrome) -> Optional[str]:
    for url in (config.GOOGLE_ONE_URL, config.GOOGLE_ONE_OFFERS_URL):
        try:
            logger.info("Navigating to %s", url)
            driver.get(url)
            time.sleep(3)

            # Auto-click "Accept All" cookies if present
            logger.info("Checking for blocking European/Cookie 'Accept all' modals...")
            for selector in (
                '[aria-label="Accept all"]',
                'button[jsname="higCR"]',
                '[data-action="accept"]',
            ):
                try:
                    elem = driver.find_element(By.CSS_SELECTOR, selector)
                    elem.click()
                    logger.info("Bypassed cookie modal using selector: %s", selector)
                    time.sleep(1)
                    break
                except NoSuchElementException:
                    continue

            link = extract_payment_link(driver)
            if link:
                return link
        except (TimeoutException, WebDriverException) as exc:
            logger.warning("Error accessing %s: %s", url, exc)

    logger.warning("Completed checking all known Google One endpoints without finding an offer.")
    return None
