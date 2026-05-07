import sys

from config.driver import init_driver

from pages.login import login
from pages.advanced import collect_advanced_info
from pages.pppoe import collect_pppoe_info
from pages.lan import collect_lan_info

from db.database import (
    init_db,
    save_device_data
)

from settings import (
    IP_LIST,
    PASSWORD,
    WEBDRIVER_TIMEOUT,
    XC220_PROTOCOL,
    XC220_PORT
)

def collect_ont_data(ip: str):
    """
    Coleta informações da ONT.
    """
    driver = None
    port = f':{XC220_PORT}' if XC220_PORT else ''

    try:
        driver, wait = init_driver(
            WEBDRIVER_TIMEOUT
        )

        driver.get(
            f'{XC220_PROTOCOL}://{ip}{port}/'
        )

        login(wait, PASSWORD)

        return {
            **collect_advanced_info(wait),
            **collect_pppoe_info(
                wait,
                driver
            ),
            **collect_lan_info(wait)
        }

    finally:
        if driver:
            driver.quit()

def main():
    """
    Fluxo principal da aplicação.
    """
    init_db()

    for ip in IP_LIST:
        data = collect_ont_data(ip)
        save_device_data(data)
        print(data)

if __name__ == '__main__':
    try:
        main()
    except RuntimeError as error:
        print(f'Erro de configuração: {error}')
        sys.exit(1)
