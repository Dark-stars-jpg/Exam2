import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


АДРЕС_ПО_УМОЛЧАНИЮ = "https://ru.wikipedia.org/wiki/Заглавная_страница"
АДРЕС = os.getenv("BASE_URL", АДРЕС_ПО_УМОЛЧАНИЮ)


@pytest.fixture(scope="session")
def браузер():
    with sync_playwright() as playwright:
        параметры = {"headless": True}
        путь_к_браузеру = os.getenv("CHROMIUM_PATH")
        if путь_к_браузеру:
            параметры["executable_path"] = путь_к_браузеру
            параметры["args"] = ["--no-sandbox"]

        экземпляр_браузера = playwright.chromium.launch(**параметры)
        yield экземпляр_браузера
        экземпляр_браузера.close()


@pytest.fixture
def страница(браузер):
    контекст = браузер.new_context(
        viewport={"width": 1440, "height": 1000},
        device_scale_factor=1,
    )
    новая_страница = контекст.new_page()
    новая_страница.set_default_timeout(15_000)
    yield новая_страница
    контекст.close()


@pytest.fixture
def адрес():
    return АДРЕС


@pytest.fixture(scope="session", autouse=True)
def создать_папку_результатов():
    Path("результаты").mkdir(exist_ok=True)

