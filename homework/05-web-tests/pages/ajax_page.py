import allure

from pages.base_page import BasePage


class AjaxPage(BasePage):
    path = "/ajax"
    heading = "AJAX Data"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.trigger = page.get_by_role("button", name="Button Triggering AJAX Request", exact=True)
        self.spinner = page.locator("#spinner")
        self.result = page.locator("#content .bg-success")

    @allure.step("Запросить данные AJAX")
    def load_data(self):
        self.trigger.click()

    @allure.step("Нажать на загруженный текст")
    def click_result(self):
        self.result.click(timeout=self.settings.ajax_timeout_ms)
