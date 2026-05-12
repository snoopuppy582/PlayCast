from __future__ import annotations

import asyncio
from types import SimpleNamespace

from playcast import Parser


def test_run_parser_launches_browser_and_closes_it(monkeypatch, fake_browser):
    created = {}

    class FakeParser:
        def __init__(self, keyword, browser, add_setup_blocker):
            created["keyword"] = keyword
            created["browser"] = browser
            created["add_setup_blocker"] = add_setup_blocker

        async def parse(self):
            return [{"name": created["keyword"]}]

    fake_module = SimpleNamespace(FakeParser=FakeParser)
    monkeypatch.setattr(Parser.importlib, "import_module", lambda _name: fake_module)

    class FakeChromium:
        def __init__(self, browser):
            self.browser = browser
            self.launch_kwargs = None

        async def launch(self, **kwargs):
            self.launch_kwargs = kwargs
            return self.browser

    class FakePlaywright:
        def __init__(self, browser):
            self.chromium = FakeChromium(browser)

    class FakePlaywrightManager:
        def __init__(self, playwright):
            self.playwright = playwright

        async def __aenter__(self):
            return self.playwright

        async def __aexit__(self, exc_type, exc, traceback):
            return False

    fake_playwright = FakePlaywright(fake_browser)
    monkeypatch.setattr(
        "playwright.async_api.async_playwright",
        lambda: FakePlaywrightManager(fake_playwright),
    )

    result = asyncio.run(
        Parser._run_parser(
            "fake.module",
            "FakeParser",
            "tablet",
            headless=True,
            add_setup_blocker=True,
        )
    )

    assert result == [{"name": "tablet"}]
    assert created["browser"] is fake_browser
    assert created["add_setup_blocker"] is True
    assert fake_browser.closed is True
    assert fake_playwright.chromium.launch_kwargs["channel"] == "chrome"
    assert fake_playwright.chromium.launch_kwargs["headless"] is True
    assert "args" in fake_playwright.chromium.launch_kwargs
