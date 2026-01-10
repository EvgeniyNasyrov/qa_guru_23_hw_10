from selene import browser, be, have
from selene.support.shared import browser
import allure


@allure.feature('Issue title test')
def test_issue_title():
    browser.open('https://github.com/your_repo/issues')

    # Явное ожидание появления элемента
    browser.element('.js-issue-title').wait_until(be.visible, timeout=10)

    # Проверка текста элемента
    browser.element('.js-issue-title').should(have.text('Expected Issue Title'))
