import pytest
from playwright.sync_api import expect

VALID_USERS = ("student", "qa.user")
VALID_PASSWORD = "pwd"
INVALID_CREDENTIALS = (
    ("student", "wrong"),
    ("", "pwd"),
    ("student", ""),
    ("", ""),
)


@pytest.mark.parametrize("username", VALID_USERS)
def test_login(sample_app, username):
    expect(sample_app.status).to_have_text("User logged out.")
    sample_app.login(username, VALID_PASSWORD)
    expect(sample_app.status).to_have_text(f"Welcome, {username}!")
    expect(sample_app.status).to_have_class("text-success")
    expect(sample_app.logout_button).to_be_visible()
    expect(sample_app.login_button).to_have_count(0)


@pytest.mark.parametrize("username,password", INVALID_CREDENTIALS,
                         ids=["wrong-password", "empty-user", "empty-password", "empty-both"])
def test_invalid_login(sample_app, username, password):
    sample_app.login(username, password)
    expect(sample_app.status).to_have_text("Invalid username/password")
    expect(sample_app.status).to_have_class("text-danger")
    expect(sample_app.username).to_have_value("")
    expect(sample_app.password).to_have_value("")
    expect(sample_app.login_button).to_be_visible()
    expect(sample_app.logout_button).to_have_count(0)


def test_logout(sample_app):
    sample_app.login("student", VALID_PASSWORD)
    expect(sample_app.status).to_have_text("Welcome, student!")
    sample_app.logout()
    expect(sample_app.status).to_have_text("User logged out.")
    expect(sample_app.status).to_have_class("text-info")
    expect(sample_app.username).to_have_value("")
    expect(sample_app.password).to_have_value("")
    expect(sample_app.login_button).to_be_visible()
