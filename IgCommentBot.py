import os
import time
import pickle
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service  # Import the Service class


# Define constants (Use environment variables or config files for credentials)
USERNAME = os.getenv('INSTAGRAM_USERNAME', 'angeloyolowlife')
PASSWORD = os.getenv('INSTAGRAM_PASSWORD', 'Eseculitogotmesimping')
URL = "https://www.instagram.com/One_Exploit/"
YOUR_COMMENT = "hello"
WAITING_TIME = 10  # Time between each comment

# Set up Firefox options for Headless mode
firefox_options = FirefoxOptions()
firefox_options.add_argument("--headless")  # Run in background without UI
firefox_options.add_argument("--disable-gpu")
firefox_options.add_argument("--no-sandbox")

# Specify the exact path to your geckodriver.exe
geckodriver_path = 'geckodriver.exe'

# Set up the Firefox WebDriver using Service to specify the driver location
service = Service(executable_path=geckodriver_path)  # Use the Service class
driver = webdriver.Firefox(service=service, options=firefox_options)

def decline_cookies():
    try:
        # Wait for the decline cookies button and click it
        button_cookie = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "button._a9--:nth-child(2)"))
        )
        button_cookie.click()
        print("Cookies declined successfully.")
    except Exception as e:
        print(f"Error declining cookies: {e}")

def login_with_cookies():
    try:
        # Load cookies if they are saved from a previous session
        if os.path.exists('cookies.pkl'):
            driver.get('https://www.instagram.com')
            cookies = pickle.load(open('cookies.pkl', 'rb'))
            for cookie in cookies:
                driver.add_cookie(cookie)
            print("Cookies loaded successfully.")
            driver.refresh()
        else:
            print("No saved cookies found. Logging in manually...")
            login()

    except Exception as e:
        print(f"Error loading cookies: {e}")
        login()

def login():
    try:
        # Open Instagram login page
        driver.get('https://www.instagram.com/accounts/login/')
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, 'username'))
        )
        
        # Enter username and password
        driver.find_element(By.NAME, 'username').send_keys(USERNAME)
        driver.find_element(By.NAME, 'password').send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        print("Logged in successfully.")
        
        # Save cookies for future sessions
        time.sleep(5)
        cookies = driver.get_cookies()
        pickle.dump(cookies, open('cookies.pkl', 'wb'))
        print("Cookies saved successfully.")

    except Exception as e:
        print(f"Error during login: {e}")

def comments():
    try:
        # Go to the specific post
        driver.get(URL)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "textarea.x1i0vuye"))
        )

        # Find the comment box
        comment_box = driver.find_element(By.CSS_SELECTOR, "textarea.x1i0vuye")

        # Loop to comment
        counter = 0
        while True:
            # Write comment
            comment_box.clear()  # Clear previous comment to avoid issues
            comment_box.send_keys(YOUR_COMMENT)
            time.sleep(0.5)

            # Click publish button
            button_publish = driver.find_element(By.XPATH, '//div[@role="button" and text()="Post"]')
            button_publish.click()

            # Increment counter and print status
            counter += 1
            print(f"Number of comments: {counter}")
            
            # Wait before posting the next comment
            time.sleep(WAITING_TIME)

    except Exception as e:
        print(f"Error during commenting: {e}")

def main():
    try:
        # Decline cookies if needed
        decline_cookies()
        
        # Login or use saved cookies
        login_with_cookies()
        
        # Start commenting
        comments()
        
    except Exception as e:
        print(f"Error in main process: {e}")
    finally:
        # Clean up and close the driver after execution
        driver.quit()

# Run the main function
if __name__ == "__main__":
    main()
