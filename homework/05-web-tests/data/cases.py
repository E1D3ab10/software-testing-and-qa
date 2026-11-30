"""Inputs and expected messages of the three Playground tasks."""
VALID_USERS = ("student", "qa.user")
VALID_PASSWORD = "pwd"
INVALID_CREDENTIALS = (
    ("student", "wrong"),
    ("", "pwd"),
    ("student", ""),
    ("", ""),
)
BUTTON_NAMES = ("Run tests", "Тест №5")
AJAX_MESSAGE = "Data loaded with AJAX get request."
