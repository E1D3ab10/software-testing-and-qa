import allure

from pages.base_page import BasePage


class SampleAppPage(BasePage):
    path = "/sampleapp"
    heading = "Sample App"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        # The application regenerates input IDs; names remain stable.
        self.username = page.get_by_placeholder("User Name", exact=True)
        self.password = page.get_by_placeholder("********", exact=True)
        self.status = page.locator("#loginstatus")
        self.login_button = page.get_by_role("button", name="Log In", exact=True)
        self.logout_button = page.get_by_role("button", name="Log Out", exact=True)

    @allure.step("Войти пользователем {username}")
    def login(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    @allure.step("Выйти из приложения")
    def logout(self):
        self.logout_button.click()
