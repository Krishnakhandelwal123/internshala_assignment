from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random, string, time

def random_email():
    return f"test{random.randint(1000,9999)}@example.com"

def random_password(length=10):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

def main():
   
    headless = False

    chrome_opts = Options()
    if headless:
        chrome_opts.add_argument("--headless=new")  # modern headless flag
        chrome_opts.add_argument("--disable-gpu")
    chrome_opts.add_argument("--no-sandbox")
    chrome_opts.add_argument("--window-size=1200,900")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_opts)
    wait = WebDriverWait(driver, 10)

    try:
        url = "http://127.0.0.1:8000/"  
        driver.get(url)

        email_el = wait.until(EC.presence_of_element_located((By.ID, "email")))
        password_el = driver.find_element(By.ID, "password")

       
        email_val = random_email()
        password_val = random_password(12)
        email_el.send_keys(email_val)
        password_el.send_keys(password_val)

        
        submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_btn.click()

        time.sleep(3)

    finally:
        driver.quit()

if __name__ == "__main__":
    main()