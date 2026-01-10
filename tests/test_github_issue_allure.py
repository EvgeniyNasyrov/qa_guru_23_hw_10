import allure
from selene import browser, have


def test_issue_title_displayed():
    repository = "EvgeniyNasyrov/qa_guru_23_hw_10"
    title_to_check = "For Example HW10"

    with allure.step("Загрузить страницу с Issues для репозитория"):
        browser.open(f"https://github.com/{repository}/issues")

    with allure.step(f"Выбрать Issue с названием '{title_to_check}' из списка"):
        browser.all('[data-testid="issue-pr-title-link"]').element_by(
            have.exact_text(title_to_check)
        ).click()

    with allure.step("Проверить, что заголовок открытого Issue совпадает"):
        browser.element('[data-testid="issue-title"]').should(
            have.exact_text(title_to_check)
        )
