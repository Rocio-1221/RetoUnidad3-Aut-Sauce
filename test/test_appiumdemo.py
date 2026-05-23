"""
Tests de UI para ApiDemos — entorno LOCAL.
Requiere: servidor Appium corriendo en http://127.0.0.1:4723 y emulador Pixel_9 activo.

Ejecutar:
    pytest test/test_apidemos.py -v --alluredir=allure-results
"""
import allure
import pytest
from scenarios import scenario_invoke_search_and_back_home, scenario_select_checks_and_back, scenario_select_checks_isolated_service, scenario_select_checks_layout_animation, scenario_select_checkbtn_hideshow_animations

pytestmark = pytest.mark.local


@allure.feature("ApiDemos - Búsqueda")
@allure.story("Invoke Search y volver al Home")
@allure.tag("local")
def test_invoke_search_and_back_home(driver):
    scenario_invoke_search_and_back_home(driver)


@allure.feature("ApiDemos - Fragment")
@allure.story("Seleccionar checkboxes en Nesting Tabs y volver a Fragment")
@allure.tag("local")
def test_select_checks_and_back(driver):
    scenario_select_checks_and_back(driver)

@allure.feature("AppiumDemos - Service")
@allure.story("Seleccionar checkbox 2 y clic boton 2")
@allure.tag("saucelabs")
def test_scenario_select_checks_isolated_service(driver):
    scenario_select_checks_isolated_service(driver)   

@allure.feature("AppiumDemos - Service")
@allure.story("Seleccionar boton Add y clic check out")
@allure.tag("saucelabs")
def test_scenario_select_checks_layout_animation(driver):
    scenario_select_checks_layout_animation(driver)  

@allure.feature("AppiumDemos - Service")
@allure.story("Seleccionar boton Add y clic check out")
@allure.tag("saucelabs")
def test_scenario_select_checkbtn_hideshow_animations(driver):
    scenario_select_checkbtn_hideshow_animations(driver)  