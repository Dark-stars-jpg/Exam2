import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


DEFAULT_BASE_URL = "https://ru.wikipedia.org/wiki/Заглавная_страница"
BASE_URL = os.getenv("BASE_URL", DEFAULT_BASE_URL)


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        options = {"headless": True}
        executable_path = os.getenv("CHROMIUM_PATH")
        if executable_path:
            options["executable_path"] = executable_path
            options["args"] = ["--no-sandbox"]

        browser_instance = playwright.chromium.launch(**options)
        yield browser_instance
        browser_instance.close()


@pytest.fixture
def page(browser):
    context = browser.new_context(
        viewport={"width": 1440, "height": 1000},
        device_scale_factor=1,
    )
    page_instance = context.new_page()
    page_instance.set_default_timeout(15_000)
    yield page_instance
    context.close()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture(scope="session", autouse=True)
def create_artifacts_directory():
    Path("artifacts").mkdir(exist_ok=True)
