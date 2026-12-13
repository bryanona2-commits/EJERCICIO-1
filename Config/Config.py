from selenium import webdriver

def iniciar_driver():

    driver = webdriver.Chrome()

    driver.maximize_window()

    return driver