import pytest
from playwright.sync_api import expect

BUTTON_NAMES = ("Run tests", "Тест №5")


@pytest.mark.parametrize("name", BUTTON_NAMES, ids=["latin", "cyrillic"])
def test_button_name(text_input, name):
    text_input.rename_button(name)
    expect(text_input.button).to_have_text(name)
    expect(text_input.name_input).to_have_value(name)


def test_replace_button_name(text_input):
    text_input.rename_button("First name")
    expect(text_input.button).to_have_text("First name")
    text_input.rename_button("Second name")
    expect(text_input.button).to_have_text("Second name")
