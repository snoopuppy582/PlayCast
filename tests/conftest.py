from __future__ import annotations

import pytest


class FakeKeyboard:
    def __init__(self) -> None:
        self.pressed: list[str] = []

    async def press(self, key: str) -> None:
        self.pressed.append(key)


class FakeLocator:
    def __init__(self, page: "FakePage") -> None:
        self.page = page
        self.wait_calls: list[dict[str, object]] = []

    @property
    def first(self) -> "FakeLocator":
        return self

    async def wait_for(self, **kwargs: object) -> None:
        self.wait_calls.append(kwargs)


class FakePage:
    def __init__(self) -> None:
        self.keyboard = FakeKeyboard()
        self.locator = FakeLocator(self)
        self.placeholder_queries: list[str] = []
        self.load_states: list[dict[str, object]] = []
        self.goto_calls: list[dict[str, object]] = []
        self.routes: list[dict[str, object]] = []
        self.failures_before_success = 0

    def get_by_placeholder(self, placeholder: str) -> FakeLocator:
        self.placeholder_queries.append(placeholder)
        return self.locator

    async def wait_for_load_state(self, state: str, **kwargs: object) -> None:
        self.load_states.append({"state": state, **kwargs})

    async def goto(self, url: str, **kwargs: object) -> None:
        self.goto_calls.append({"url": url, **kwargs})
        if self.failures_before_success > 0:
            self.failures_before_success -= 1
            from parsers.base import async_api

            raise async_api.TimeoutError("simulated timeout")

    async def route(self, pattern: str, handler: object) -> None:
        self.routes.append({"pattern": pattern, "handler": handler})


class FakeContext:
    def __init__(self) -> None:
        self.pages: list[FakePage] = []
        self.stealth_applied = False

    async def new_page(self) -> FakePage:
        page = FakePage()
        self.pages.append(page)
        return page


class FakeBrowser:
    def __init__(self, context: FakeContext | None = None) -> None:
        self.context = context or FakeContext()
        self.new_context_kwargs: dict[str, object] | None = None
        self.closed = False

    async def new_context(self, **kwargs: object) -> FakeContext:
        self.new_context_kwargs = kwargs
        return self.context

    async def close(self) -> None:
        self.closed = True


@pytest.fixture
def fake_browser() -> FakeBrowser:
    return FakeBrowser()


@pytest.fixture
def fake_page() -> FakePage:
    return FakePage()
