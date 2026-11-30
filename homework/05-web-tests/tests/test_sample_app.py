import allure
import pytest
from playwright.sync_api import expect

from data.cases import INVALID_CREDENTIALS, VALID_PASSWORD, VALID_USERS

pytestmark = [allure.parent_suite("ДЗ 5. Web"), allure.suite("Sample App")]


@pytest.mark.parametrize("username", VALID_USERS)
@allure.title("Вход с верным паролем: {username}")
def test_login(sample_app, username):
    expect(sample_app.status).to_have_text("User logged out.")
    sample_app.login(username, VALID_PASSWORD)
    with allure.step("Проверить приветствие и кнопку выхода"):
        expect(sample_app.status).to_have_text(f"Welcome, {username}!")
        expect(sample_app.status).to_have_class("text-success")
        expect(sample_app.logout_button).to_be_visible()
        expect(sample_app.login_button).to_have_count(0)


@pytest.mark.parametrize("username,password", INVALID_CREDENTIALS,
                         ids=["wrong-password", "empty-user", "empty-password", "empty-both"])
@allure.title("Ошибочные учетные данные: {username}, {password}")
def test_invalid_login(sample_app, username, password):
    sample_app.login(username, password)
    with allure.step("Проверить ошибку, очистку полей и отсутствие входа"):
        expect(sample_app.status).to_have_text("Invalid username/password")
        expect(sample_app.status).to_have_class("text-danger")
        expect(sample_app.username).to_have_value("")
        expect(sample_app.password).to_have_value("")
        expect(sample_app.login_button).to_be_visible()
        expect(sample_app.logout_button).to_have_count(0)


@allure.title("Выход возвращает форму в исходное состояние")
def test_logout(sample_app):
    sample_app.login("student", VALID_PASSWORD)
    expect(sample_app.status).to_have_text("Welcome, student!")
    sample_app.logout()
    with allure.step("Проверить статус, поля и кнопку входа"):
        expect(sample_app.status).to_have_text("User logged out.")
        expect(sample_app.status).to_have_class("text-info")
        expect(sample_app.username).to_have_value("")
        expect(sample_app.password).to_have_value("")
        expect(sample_app.login_button).to_be_visible()
