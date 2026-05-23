from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class layoutAnimationsPage(BasePage):
    """Page Object de la pantalla Layout Animations con clic boton y marcar check."""

    _BOTONADD = (AppiumBy.ID, "io.appium.android.apis:id/addNewButton")
    _CHECKOUT = (AppiumBy.ID, "io.appium.android.apis:id/changingDisappearingCB")

    def is_displayed(self) -> bool:
        """Verifica que el check out está visible."""
        return self.is_element_present(self._CHECKOUT)

    def select_botonadd(self) -> "layoutAnimationsPage":
        """Selecciona el boton 1 """
        self.wait_and_click(self._BOTONADD)
        return self
 
    def select_checkout_if_unchecked(self) -> "layoutAnimationsPage":
        """Selecciona el checkbox 2 que esta dentro de la pantalla."""
        check = self.wait_for_element(self._CHECKOUT)
        if not check.is_selected():
            check.click()
        return self

 
