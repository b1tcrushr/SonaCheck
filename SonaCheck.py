import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# config -- enter own username and password, discorb webhook and (optional) role id for pings
SONA_USERNAME = "username"
SONA_PASSWORD = "password"
DISCORD_WEBHOOK_URL = "https://discord.com/..."
SONA_ROLE_ID = "9999999999999999999"

# sona URLs -- update if these change :  )
LOGIN_URL = "https://wlu-ls.sona-systems.com/default.aspx"
STUDIES_URL = "https://wlu-ls.sona-systems.com/all_exp_participant.aspx"

def send_discord_notification(message):
    # for no role pings --> payload = {"content": message}
    payload = {
        "content": f"<@&{SONA_ROLE_ID}> {message}",
        "allowed_mentions": {"roles": [SONA_ROLE_ID]}
    }
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        if response.status_code == 204:
            print("sent notification to discord")
        else:
            print(f"failed to send notification - code: {response.status_code}")
    except Exception as e:
        print(f"error connecting to webhook")

def check_sona_studies():    
    # headless chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless=new") 
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # init browser driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    try:
        # login page
        driver.get(LOGIN_URL)
        time.sleep(2)
        
        # login credentials
        driver.find_element(By.ID, "ctl00_ContentPlaceHolder1_userid").send_keys(SONA_USERNAME)
        driver.find_element(By.ID, "pw").send_keys(SONA_PASSWORD)
        
        # login click
        driver.find_element(By.ID, "ctl00_ContentPlaceHolder1_default_auth_button").click()
        time.sleep(3)
        
        # available studies page
        driver.get(STUDIES_URL)
        time.sleep(2)
        
        # check page text
        page_source = driver.page_source
        target_text = "No studies are available at this time." # update if this changes
        
        timestamp = time.strftime("%a %b %d %I:%M %p")

        if target_text in page_source:
            print(f"{timestamp} - no new studies")
        else:
            print(f"{timestamp} - potential new study")
            send_discord_notification(
                f"new sona study (maybe)\n"
                f"{LOGIN_URL}"
            )
            
    except Exception as e:
        print(f"error during execution")
        # send_discord_notification(f"something went wrong :  ( {e}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    check_sona_studies()