import pytest
from selenium import webdrive
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import BY
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
 



from pages.LoginPage import LoginPage



def test_01_login(driver):
    

    login=LoginPage(driver)

    driver.get("https://www.saucedemo.com/")
    
    login.generar_login("standard_user", "secret_sauce")
    
    WebDriverWait(driver,10).until()
    
    assert "/inventory.html" in driver_current_url, "ERROR: No se redirigio a /inventory.html"