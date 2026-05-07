from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

def init_driver(timeout: int):
    """
    Inicializa uma nova instância do WebDriver Chrome.

    :param timeout: Tempo máximo de espera do WebDriverWait.
    """
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, timeout)

    return driver, wait
