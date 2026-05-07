from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from utils.elements import (
    get_clickable_element,
    build_ip_from_octets
)

def collect_lan_info(wait: WebDriverWait):
    """
    Coleta informações LAN.
    """
    get_clickable_element(
        wait,
        By.XPATH,
        "//a[@url='dhcp.htm']"
    ).click()

    return {
        'lan': {
            'dns1': build_ip_from_octets(
                wait,
                By.CSS_SELECTOR,
                '.dnsserver1-address-cell'
            ),
            'dns2': build_ip_from_octets(
                wait,
                By.CSS_SELECTOR,
                '.dnsserver2-address-cell'
            )
        }
    }
