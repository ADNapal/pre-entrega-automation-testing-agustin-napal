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
