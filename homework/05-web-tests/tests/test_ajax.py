from playwright.sync_api import expect

AJAX_MESSAGE = "Data loaded with AJAX get request."


def test_ajax_data(ajax):
    expect(ajax.result).to_have_count(0)
    expect(ajax.spinner).to_be_hidden()
    ajax.load_data()
    expect(ajax.spinner).to_be_visible()
    expect(ajax.result).to_have_text(AJAX_MESSAGE, timeout=30_000)
    expect(ajax.result).to_have_count(1)
    expect(ajax.spinner).to_be_hidden()
    ajax.click_result()
    expect(ajax.result).to_be_visible()
