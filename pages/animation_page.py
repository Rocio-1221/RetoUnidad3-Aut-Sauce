from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AnimationPage(BasePage):
    """Page Object del submenú Animation."""
    _LAYOUTANIMATION = (AppiumBy.ACCESSIBILITY_ID, "Layout Animations")
    _HIDESHOWANIMATIONS = (AppiumBy.ACCESSIBILITY_ID, "Hide-Show Animations")
    
    def go_to_layout_animation(self):
        """Navega al submenú Animation y retorna AnimationPage."""
        from pages.layout_animations_page import layoutAnimationsPage
        self.wait_and_click(self._LAYOUTANIMATION)
        return layoutAnimationsPage(self.driver)
    
    def go_to_hide_show_animations(self):
        """Navega al submenú Animation y retorna HideShowPage."""
        from pages.hide_show_animations_page import hideShowPage
        self.wait_and_click(self._HIDESHOWANIMATIONS)
        return hideShowPage(self.driver)