import allure
import pytest
from playwright.sync_api import expect

from data.cases import BUTTON_NAMES

pytestmark = [allure.parent_suite("ДЗ 5. Web"), allure.suite("Text Input")]


@pytest.mark.parametrize("name", BUTTON_NAMES, ids=["latin", "cyrillic"])
@allure.title("Имя кнопки меняется на введенное: {name}")
def test_button_name(text_input, name):
    text_input.rename_button(name)
    with allure.step("Проверить текст кнопки и значение поля"):
        expect(text_input.button).to_have_text(name)
        expect(text_input.name_input).to_have_value(name)


@allure.title("Имя кнопки можно заменить повторным вводом")
def test_replace_button_name(text_input):
    text_input.rename_button("First name")
    expect(text_input.button).to_have_text("First name")
    text_input.rename_button("Second name")
    expect(text_input.button).to_have_text("Second name")
