import allure
from playwright.sync_api import expect

from data.cases import AJAX_MESSAGE

pytestmark = [allure.parent_suite("ДЗ 5. Web"), allure.suite("AJAX Data")]


@allure.title("Дождаться AJAX-данных и нажать на загруженный текст")
def test_ajax_data(ajax):
    expect(ajax.result).to_have_count(0)
    expect(ajax.spinner).to_be_hidden()
    ajax.load_data()
    with allure.step("Проверить индикатор загрузки"):
        expect(ajax.spinner).to_be_visible()
    with allure.step("Дождаться ответа и проверить результат"):
        expect(ajax.result).to_have_text(AJAX_MESSAGE, timeout=ajax.settings.ajax_timeout_ms)
        expect(ajax.result).to_have_count(1)
        expect(ajax.spinner).to_be_hidden()
    ajax.click_result()
    expect(ajax.result).to_be_visible()
