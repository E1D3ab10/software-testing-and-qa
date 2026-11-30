from pages.base_page import BasePage


class SampleAppPage(BasePage):
    path = "/sampleapp"
    heading = "Sample App"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.username = page.get_by_placeholder("User Name", exact=True)
        self.password = page.get_by_placeholder("********", exact=True)
        self.status = page.locator("#loginstatus")
        self.login_button = page.get_by_role("button", name="Log In", exact=True)
        self.logout_button = page.get_by_role("button", name="Log Out", exact=True)

    def login(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def logout(self):
        self.logout_button.click()
