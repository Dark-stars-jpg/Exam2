import re

from playwright.sync_api import expect


SEARCH_QUERY = "автоматизация тестирования браузера и сайта"


def find_articles(page, base_url):
    page.goto(base_url, wait_until="domcontentloaded")

    search_input = page.locator("#searchInput")
    expect(search_input).to_be_visible()
    search_input.fill(SEARCH_QUERY)
    search_input.press("Enter")

    expect(page.locator("#firstHeading")).to_contain_text("Результаты поиска")

    results = page.locator(".mw-search-result-heading a")
    expect(results.first).to_be_visible()
    return results


def test_main_page_contains_text(page, base_url):
    page.goto(base_url, wait_until="domcontentloaded")

    expect(page.locator("#content")).to_contain_text("Добро пожаловать в Википедию")
    expect(page.locator("#content")).to_contain_text(
        "свободную энциклопедию, которую может редактировать каждый"
    )


def test_search_form_shows_results(page, base_url):
    results = find_articles(page, base_url)

    assert results.count() > 0


def test_search_result_opens_article(page, base_url):
    results = find_articles(page, base_url)
    article_title = results.first.inner_text().strip()

    results.first.click()

    expect(page).to_have_url(re.compile(r"/wiki/[^/?#]+/?$"))

    heading = page.locator("#firstHeading")
    expect(heading).to_be_visible()
    expect(heading).to_contain_text(article_title)

    page.screenshot(
        path="artifacts/wikipedia-article.png",
        full_page=True,
    )
