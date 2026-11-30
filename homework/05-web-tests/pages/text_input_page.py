import allure

from pages.base_page import BasePage


class TextInputPage(BasePage):
    path = "/textinput"
    heading = "Text Input"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.name_input = page.get_by_label("Set New Button Name", exact=True)
        self.button = page.locator("#updatingButton")

    @allure.step("Ввести имя кнопки: {name}")
    def rename_button(self, name: str):
        self.name_input.fill("")
        self.name_input.press_sequentially(name)
        self.name_input.press("Tab")
        self.button.click()
