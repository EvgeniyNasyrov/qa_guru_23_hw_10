import allure
from selene import browser, have


@allure.step("Открыть страницу Issues для репозитория: {repo}")
def open_issues_page(repo):
    browser.open(f"https://github.com/{repo}/issues")


@allure.step("Перейти к Issue с заголовком: {title}")
def open_issue_by_title(title):
    browser.all('[data-testid="issue-pr-title-link"]').element_by(
        have.exact_text(title)
    ).click()


@allure.step("Проверить, что заголовок Issue равен: {title}")
def verify_issue_title(title):
    browser.element('[data-testid="issue-title"]').should(
        have.exact_text(title)
    )


def test_issue_title_displayed():
    repository = "EvgeniyNasyrov/qa_guru_23_hw_10"
    title_to_check = "For Example HW10"

    open_issues_page(repository)
    open_issue_by_title(title_to_check)
    verify_issue_title(title_to_check)
