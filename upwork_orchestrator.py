# # # ==================
# # # Imports & Setup
# # # ==================
import os
# ----------------------------------------------------------------------------------
import undetected_chromedriver as uc
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
# ----------------------------------------------------------------------------------
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException, WebDriverException, ElementClickInterceptedException, ElementNotInteractableException
# ----------------------------------------------------------------------------------
from selenium.webdriver.common.keys import Keys
# ----------------------------------------------------------------------------------
from pathlib import Path

# # # ==================
# # # Global Constants
# # # ==================
# Base URL for Upwork
main_url = "https://www.upwork.com/nx/find-work/best-matches"

# Directory to store user data (cookies, sessions, etc.)
user_data = "userData"

# # # ==================
# # # Main Functions
# # # ==================
def get_chrome_driver(
    headless=False,
    user_data_dir="userData",
    profile_name="UpworkProfile",
):
    """
    Create a Chrome driver with a dedicated persistent profile.
    """

    base_dir = Path(__file__).resolve().parent
    user_data_path = (base_dir / user_data_dir).resolve()
    user_data_path.mkdir(parents=True, exist_ok=True)

    options = uc.ChromeOptions()

    # Persistent dedicated profile
    options.add_argument(f"--user-data-dir={user_data_path}")
    options.add_argument(f"--profile-directory={profile_name}")

    # Keep the browser setup minimal and natural
    options.add_argument("--lang=en-US,en")
    options.add_argument("--start-maximized")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")

    # Avoid adding too many suspicious flags unless truly needed
    # options.add_argument("--disable-blink-features=AutomationControlled")
    # options.add_argument("--no-sandbox")
    # options.add_argument("--disable-dev-shm-usage")
    # options.add_argument("--disable-infobars")
    # options.add_argument("--disable-features=IsolateOrigins,site-per-process")
    # options.add_argument("--disable-site-isolation-trials")

    if headless:
        options.add_argument("--headless=new")

    driver = uc.Chrome(
        options=options,
        use_subprocess=True,
        headless=headless,
        version_main=145
    )

    if not headless:
        driver.set_window_size(1280, 800)

    return driver

# # # ==================
# # # Main Program
# # # ==================

if __name__ == "__main__":
    print ('=== Upwork Orchestrator ===')

    # Visit the main_url
    driver = get_chrome_driver(
        headless=False,
        user_data_dir="userData",
        profile_name="UpworkProfile"
    )

    # Visit the main_url
    driver.get(main_url)

    input ("Press Enter after logging in and navigating to the desired page...")