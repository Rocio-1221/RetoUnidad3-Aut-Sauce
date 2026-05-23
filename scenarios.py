"""
Escenarios de prueba compartidos entre entornos local y Sauce Labs.
Cada función recibe un driver ya inicializado y ejecuta el flujo completo.
"""
import allure
from pages.home_page import HomePage


def scenario_invoke_search_and_back_home(driver):
    """Navega App → Search → Invoke Search, introduce texto y verifica Home."""
    home = HomePage(driver)

    with allure.step("Navegar a App > Search > Invoke Search"):
        invoke_search = (
            home
            .go_to_app()
            .go_to_search()
            .go_to_invoke_search()
        )

    with allure.step("Introducir texto en el campo de búsqueda"):
        invoke_search.enter_query("hola")

    with allure.step("Volver 3 niveles hasta Home"):
        driver.back()
        driver.back()
        driver.back()

    with allure.step("Verificar que la pantalla Home está visible"):
        assert home.is_displayed(), "La pantalla Home no está visible tras volver"


def scenario_select_checks_and_back(driver):
    """Navega App → Fragment → Nesting Tabs, selecciona checkboxes y verifica Fragment."""
    home = HomePage(driver)

    with allure.step("Navegar a App > Fragment"):
        fragment_page = (
            home
            .go_to_app()
            .go_to_fragment()
        )

    with allure.step("Navegar a Nesting Tabs y seleccionar ambos checkboxes"):
        nesting = fragment_page.go_to_nesting_tabs()
        nesting.select_check1_if_unchecked().select_check2_if_unchecked()

    with allure.step("Volver a Fragment"):
        returned_fragment = nesting.go_back()

    with allure.step("Verificar que la pantalla Fragment está visible"):
        assert returned_fragment.is_displayed(), "La pantalla Fragment no está visible tras volver"



def scenario_select_checks_isolated_service(driver):
    """ Navega App → Service → Isolated service, selecciona checkbox 2 y click en boton 2 """
    home = HomePage(driver)

    with allure.step("Navegar a App > Service"):
        service_page = (
            home
            .go_to_app()
            .go_to_service()
        )

    with allure.step("Navegar a Isolated Service"):
        isolated = service_page.go_to_isolated_service()

    with allure.step("Verificar que la pantalla Isolated este visible"):
        assert isolated.is_displayed(), "La pantalla esta visible"

    with allure.step("Hacer Clic en el Boton 2"):
        isolated.select_boton1()

    with allure.step("Hacer Clic en el check 2"):
        isolated.select_check1_if_unchecked()


def scenario_select_checks_layout_animation(driver):
    """ Navega Animation → Layout Animations, click en boton Add y selecciona checkbox out """

    home = HomePage(driver)

    with allure.step("Navegar Animation a > Layout Animations"):
        layout = (
            home
            .go_to_animation()
            .go_to_layout_animation()
        )

    with allure.step("Verificar que la pantalla layout Animations este visible"):
        assert layout.is_displayed(), "La pantalla esta visible"

    with allure.step("Hacer Clic en el Boton Add"):
        layout.select_botonadd()

    with allure.step("Hacer Clic en el check out"):
        layout.select_checkout_if_unchecked()

def scenario_select_checkbtn_hideshow_animations(driver):
    """ Navega Animation → Hide Show Animations, click en boton Show y selecciona checkbox Hide """

    home = HomePage(driver)

    with allure.step("Navegar Animation a > Hide Show Animations"):
        hide = (
            home
            .go_to_animation()
            .go_to_hide_show_animations()
        )

    with allure.step("Verificar que la pantalla Hide Show Animations este visible"):
        assert hide.is_displayed(), "La pantalla esta visible"

    with allure.step("Hacer Clic en el Boton Show"):
        hide.select_showbtn()

    with allure.step("Hacer Clic en el check Hide"):
        hide.select_checkhide_if_unchecked()        


        