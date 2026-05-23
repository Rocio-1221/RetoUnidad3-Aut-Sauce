from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class isolatedServicePage(BasePage):
    """Page Object de la pantalla Isolated Service controller con checkboxes y boton."""

    _BOTON1 = (AppiumBy.ID, "io.appium.android.apis:id/start2")
    _CHECK1 = (AppiumBy.ID, "io.appium.android.apis:id/bind2")

    def is_displayed(self) -> bool:
        """Verifica que el checkbox 1 está visible."""
        return self.is_element_present(self._CHECK1)

    def select_boton1(self) -> "isolatedServicePage":
        """Selecciona el boton 1 """
        self.wait_and_click(self._BOTON1)
        return self

    def select_check1_if_unchecked(self) -> "isolatedServicePage":
        """Selecciona el checkbox 2 que esta dentro de la pantalla."""
        check = self.wait_for_element(self._CHECK1)
        if not check.is_selected():
            check.click()
        return self

 
