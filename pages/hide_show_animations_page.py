from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class hideShowPage(BasePage):
    """Page Object de la pantalla Hide-Show Animations controller con checkbox Hide y boton show."""

    _SHOWBTN = (AppiumBy.ID, "io.appium.android.apis:id/addNewButton")
    _CHECKHIDE = (AppiumBy.ID, "io.appium.android.apis:id/hideGoneCB")

    def is_displayed(self) -> bool:
        """Verifica que el checkbox 1 está visible."""
        return self.is_element_present(self._CHECKHIDE)

    def select_showbtn(self) -> "hideShowPage":
        """Selecciona el boton Show """
        self.wait_and_click(self._SHOWBTN)
        return self

    def select_checkhide_if_unchecked(self) -> "hideShowPage":
        """Selecciona el checkbox hide que esta dentro de la pantalla."""
        check = self.wait_for_element(self._CHECKHIDE)
        if not check.is_selected():
            check.click()
        return self

