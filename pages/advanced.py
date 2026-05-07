from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from utils.elements import (
    get_clickable_element,
    get_element_value
)

def collect_advanced_info(
    wait: WebDriverWait,
):
    """
    Coleta informações da seção Avançado.
    """
    get_clickable_element(
        wait,
        By.ID,
        'advanced'
    ).click()

    return {
        'optical': {
            'rx': get_element_value(wait, 'rxPow'),
            'tx': get_element_value(wait, 'txPow')
        },
        'wan': {
            'dns1': get_element_value(wait, 'DNS1V4'),
            'dns2': get_element_value(wait, 'DNS2V4')
        }
    }
