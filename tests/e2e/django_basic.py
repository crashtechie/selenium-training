import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get credentials from environment variables
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin01")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "password1")
TEST_USERNAME = os.getenv("TEST_USERNAME", "testuser01")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "pa$word01")
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")


def admin_login():
    driver = webdriver.Chrome()
    driver.get(f"{BASE_URL}/admin/")
    driver.implicitly_wait(0.5)
    
    username_textbox = driver.find_element(By.NAME, "username")
    password_textbox = driver.find_element(By.NAME, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
    
    # input username and password from environment variables
    username_textbox.send_keys(ADMIN_USERNAME)
    password_textbox.send_keys(ADMIN_PASSWORD)
    login_button.click()
    
    return driver


def test_server_running():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    
    title = driver.title
    driver.implicitly_wait(0.5)
    header1 = driver.find_element(By.TAG_NAME, "h1")
        
    # Validate the header text
    assert header1.text == "The install worked successfully! Congratulations!"
    
    driver.quit()


def test_admin_login():
    driver = admin_login()
    
    # Validate login was successful
    assert "Django site admin" in driver.title
    
    driver.quit()


def test_add_user():
    driver = admin_login()
    driver.get(f"{BASE_URL}/admin/auth/user/add/")
    
    username_textbox = driver.find_element(By.ID, "id_username")
    username_textbox.send_keys(TEST_USERNAME)
    
    password_textbox = driver.find_element(By.ID, "id_password1")
    password_textbox.send_keys(TEST_PASSWORD)
    password2_textbox = driver.find_element(By.ID, "id_password2")
    password2_textbox.send_keys(TEST_PASSWORD)
    
    save_button = driver.find_element(By.CSS_SELECTOR, "input[name='_save']")
    save_button.click()
    
    driver.implicitly_wait(0.5)
    
    # Validate user was added successfully
    success_message = driver.find_element(By.CSS_SELECTOR, ".messagelist .success")
    assert "was added successfully" in success_message.text
        
    driver.quit()
