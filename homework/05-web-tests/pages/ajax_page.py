from pages.base_page import BasePage


class AjaxPage(BasePage):
    path = "/ajax"
    heading = "AJAX Data"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.trigger = page.get_by_role("button", name="Button Triggering AJAX Request", exact=True)
        self.spinner = page.locator("#spinner")
        self.result = page.locator("#content .bg-success")

    def load_data(self):
        self.trigger.click()

    def click_result(self):
        self.result.click(timeout=30_000)
