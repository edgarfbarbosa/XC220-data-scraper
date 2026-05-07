import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from settings import DEFAULT_SLEEP

def get_clickable_element(
    wait: WebDriverWait,
    selector: By,
    value: str
):
    """
    Aguarda e retorna um elemento clicável.

    :param wait: Instância do WebDriverWait.
    :param selector: Tipo de seletor.
    :param value: Valor do seletor.
    """
    time.sleep(DEFAULT_SLEEP)

    return wait.until(
        EC.element_to_be_clickable((selector, value))
    )

def get_element_value(
    wait: WebDriverWait,
    element_id: str,
    attribute: str = 'value'
):
    """
    Aguarda um elemento e retorna o atributo informado.

    :param wait: Instância do WebDriverWait.
    :param element_id: ID do elemento HTML.
    :param attribute: Atributo a ser retornado.
    """
    element = wait.until(
        EC.presence_of_element_located((By.ID, element_id))
    )

    return element.get_attribute(attribute)

def build_ip_from_octets(
    wait: WebDriverWait,
    selector: By,
    value: str
):
    """
    Concatena octetos de IP localizados na página.

    :param wait: Instância do WebDriverWait.
    :param selector: Tipo de seletor.
    :param value: Valor do seletor.
    """
    octets = wait.until(
        EC.presence_of_all_elements_located((selector, value))
    )

    return '.'.join(
        octet.get_attribute('value')
        for octet in octets
    )
