import re

from playwright.sync_api import expect


ПОИСКОВЫЙ_ЗАПРОС = "автоматизация тестирования браузера и сайта"


def найти_статьи(страница, адрес):
    страница.goto(адрес, wait_until="domcontentloaded")

    поле_поиска = страница.locator("#searchInput")
    expect(поле_поиска).to_be_visible()
    поле_поиска.fill(ПОИСКОВЫЙ_ЗАПРОС)
    поле_поиска.press("Enter")

    expect(страница.locator("#firstHeading")).to_contain_text("Результаты поиска")

    результаты = страница.locator(".mw-search-result-heading a")
    expect(результаты.first).to_be_visible()
    return результаты


def test_главная_страница(страница, адрес):
    страница.goto(адрес, wait_until="domcontentloaded")

    expect(страница.locator("#content")).to_contain_text("Добро пожаловать в Википедию")
    expect(страница.locator("#content")).to_contain_text(
        "свободную энциклопедию, которую может редактировать каждый"
    )


def test_поиск_по_сайту(страница, адрес):
    результаты = найти_статьи(страница, адрес)

    assert результаты.count() > 0


def test_открытие_статьи(страница, адрес):
    результаты = найти_статьи(страница, адрес)
    название_статьи = результаты.first.inner_text().strip()

    результаты.first.click()

    expect(страница).to_have_url(re.compile(r"/wiki/[^/?#]+/?$"))

    заголовок = страница.locator("#firstHeading")
    expect(заголовок).to_be_visible()
    expect(заголовок).to_contain_text(название_статьи)

    страница.screenshot(
        path="результаты/страница-статьи.png",
        full_page=True,
    )

