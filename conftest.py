#Configuracion para comunicarse con el browser
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options

#informacion para compartir los driver en cada test, comunica el codigo con el navegador
@pytest.fixture(scope="module")
def driver():
    service = Service(GeckoDriverManager().install())
    
    options = Options()
    options.add_argument('--lang=es')
    options.add_argument('--disable-notifications')
    options.add_argument('--disable-popup-blocking')
    options.add_argument('--disable-infobars')
    
    driver = webdriver.Firefox(service=service, options=options)
    
    #driver.implicitly_wait(5) #tiempo de espera maximo de un elemnto

    yield driver

    driver.quit()

def pytest_html_report_title(report):
    report.title = "Reporte de Automatizacion"


### Captura de pantalla de los errores en el test
import re
import base64
from pathlib import Path
from datetime import datetime


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:

        driver = item.funcargs.get("driver")

        if driver:
            carpeta = Path("reports/screenshots")
            carpeta.mkdir(parents=True, exist_ok=True)
            
            # archivo = Path(item.path).name
            # fecha_hora = datetime.now().strftime("%Y/%m/%d_%H-%M-%S")

            nombre = re.sub(
                r"[^a-zA-Z0-9_-]",
                "_",
                item.nodeid
            )

            ruta_captura = carpeta / f"{nombre}.png"

            captura = driver.save_screenshot(str(ruta_captura))

            if captura:
                imagen_base64 = base64.b64encode(
                    ruta_captura.read_bytes()
                ).decode("utf-8")

                extras = getattr(reporte, "extras", [])

                extras.append(
                    pytest_html.extras.png(
                        imagen_base64,
                        name="captura de error"
                    )
                )

                reporte.extras = extras  