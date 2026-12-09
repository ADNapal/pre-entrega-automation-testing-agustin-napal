# Test de la pagina web para demos -saucedemo-
import pytest
from pathlib import Path
import json

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC #renombrado a 'EC' para reducir escritura

from pages.LoginPage import LoginPage
from data.datos import data_login

from utils.helpers import logger

RUTA_JSON = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "usuarios.json"
)

def leer_datos_json():
    lista_usuarios = []
    with open(RUTA_JSON, mode='r', encoding='utf-8', newline='') as archivo:
        leer = json.load(archivo)

        for fila in leer :
            usuario = fila['usuario']
            password = fila['password']

            lista_usuarios.append((usuario,password))
    return lista_usuarios


#Ingresa al login, carga los datos de usuario, hace click y verifica la pagina objetivo
@pytest.mark.sauce
@pytest.mark.parametrize("usuario,password",leer_datos_json()) #data_login = leer_datos_json()
def test_01_login(driver,usuario,password):
    logger.info("Iniciando login usuario %s.",usuario)
    #crea objeto
    login = LoginPage(driver)
    driver.get("https://www.saucedemo.com/")

    login.hacer_Login(usuario,password) #se pasan usuario y pass para el login
    WebDriverWait(driver, 5).until(EC.url_contains("/inventory.html")) #espera x seg por si tarda en cargar la pagina

    logger.info("Verificando redireccion.")
    assert "/inventory.html" in driver.current_url , "ERROR: No se redirigir a la pagina objetivo."

#verificar los titulos
#def test_02A_verificar_titulo_ventana(driver):

 #   page_titel= driver.title

 #   assert page_titel == "Swag Labs" , "ERROR: El titulo de la ventana no es 'Swag Labs'."

#def test_02B_verificar_titulo_section(driver):

#    section_titel= driver.find_element(By.CLASS_NAME, 'title').text

#    assert section_titel == "Products" , "ERROR: El titulo de la secion no es 'Products'."

#comprobar existencia de productos en pagina
#def test_03_comprobar_elementos(driver):
#    inventario_items = driver.find_elements(By.CLASS_NAME, 'inventory_list') #busca un contenedor padre con varios elementos
#    #comprueba si el contenedor tiene elementos.
#    assert len(inventario_items) > 0 , "ERROR: no se encontro productos visibles"

#validar elementos importantes en interfas
#def test_04_comprobar_interfaz(driver):

#    menu_button = driver.find_element(By.ID, 'react-burger-menu-btn')
#    bar_filtro = driver.find_element(By.CLASS_NAME, 'product_sort_container')

#    assert menu_button.is_displayed , "ERROR: el menu no esta visible"
#    assert bar_filtro.is_displayed , "ERROR: el filtro no esta visible"

#def test_05_agregar_producto_carrito(driver):

#    first_item= driver.find_elements(By.CLASS_NAME, 'inventory_item')[0]

#    boton_agregar= first_item.find_element(By.TAG_NAME, 'button')
#    boton_agregar.click()

#    WebDriverWait(driver, 5).until(
#        EC.text_to_be_present_in_element((By.CSS_SELECTOR, '.inventory_item button'), 'Remove')
#        ) #espera hasta x cantidad de tiempo para encontrar un elemento

#    boton_agregar= first_item.find_element(By.TAG_NAME, 'button')

#    assert boton_agregar.text.capitalize() == 'Remove' , 'ERROR: el boton no cambio a "Remove"'

#def test_06_verificar_contador_carrito(driver):

#    contador_carrito= driver.find_element(By.CLASS_NAME, 'shopping_cart_badge').text

    #WebDriverWait(driver, 5)

#    assert contador_carrito == "1", f'Error: se esperaba 1, se obtuvo {contador_carrito}'

#def test_07_navegar_carrito(driver):
#    driver.find_element(By.CLASS_NAME, 'shopping_cart_link').click()

#    assert "/cart.html" in driver.current_url, 'Error: no se dirigio a la pag /cart.html'

