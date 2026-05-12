from __future__ import annotations

import asyncio

import pytest

from parsers import base
from parsers.base import Parse


def test_init_context_sets_locale_and_applies_stealth(monkeypatch, fake_browser):
    async def apply_stealth(context):
        context.stealth_applied = True

    monkeypatch.setattr(base.Malenia, "apply_stealth", apply_stealth)
    monkeypatch.setattr(base, "get_UserAgent", lambda: "test-user-agent")

    parser = Parse("phone", fake_browser, add_setup_blocker=False)

    asyncio.run(parser.init_context())

    assert parser.context is fake_browser.context
    assert fake_browser.context.stealth_applied is True
    assert fake_browser.new_context_kwargs["locale"] == "ru-RU"
    assert fake_browser.new_context_kwargs["timezone_id"] == "Europe/Moscow"
    assert fake_browser.new_context_kwargs["user_agent"] == "test-user-agent"
    assert fake_browser.new_context_kwargs["permissions"] == []


def test_search_enter_types_keyword_and_submits(monkeypatch, fake_browser, fake_page):
    typed: list[tuple[object, str]] = []

    async def fake_human_type(locator, text):
        typed.append((locator, text))

    monkeypatch.setattr(base, "human_type", fake_human_type)
    parser = Parse("laptop", fake_browser, add_setup_blocker=False)
    parser.page = fake_page

    asyncio.run(parser._search_enter("Search products"))

    assert fake_page.placeholder_queries == ["Search products"]
    assert fake_page.locator.wait_calls == [{"state": "visible", "timeout": 10000}]
    assert typed == [(fake_page.locator, "laptop")]
    assert fake_page.keyboard.pressed == ["Enter"]
    assert fake_page.load_states == [{"state": "domcontentloaded", "timeout": 10000}]


def test_setup_blocker_registers_route_when_page_exists(fake_browser, fake_page):
    parser = Parse("monitor", fake_browser, add_setup_blocker=True)
    parser.page = fake_page

    asyncio.run(parser._setup_blocker())

    assert fake_page.routes
    assert fake_page.routes[0]["pattern"] == "**/*"


def test_try_load_page_retries_timeouts_then_succeeds(monkeypatch, fake_browser, fake_page):
    async def no_sleep(_seconds):
        return None

    monkeypatch.setattr(base.asyncio, "sleep", no_sleep)

    parser = Parse("camera", fake_browser, add_setup_blocker=False)
    fake_page.failures_before_success = 2
    parser.page = fake_page

    asyncio.run(parser._try_load_page("https://example.com/search"))

    assert len(fake_page.goto_calls) == 3
    assert all(call["url"] == "https://example.com/search" for call in fake_page.goto_calls)
    assert all(call["wait_until"] == "domcontentloaded" for call in fake_page.goto_calls)
    assert all(call["referer"] == "https://google.com" for call in fake_page.goto_calls)


def test_try_load_page_raises_after_three_timeouts(monkeypatch, fake_browser, fake_page):
    async def no_sleep(_seconds):
        return None

    monkeypatch.setattr(base.asyncio, "sleep", no_sleep)

    parser = Parse("camera", fake_browser, add_setup_blocker=False)
    fake_page.failures_before_success = 3
    parser.page = fake_page

    with pytest.raises(base.async_api.TimeoutError):
        asyncio.run(parser._try_load_page("https://example.com/search"))

    assert len(fake_page.goto_calls) == 3
