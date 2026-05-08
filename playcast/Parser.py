import importlib
from typing import Any
from data.config import DEFAULT_LAUNCH_ARGS

async def _run_parser(
        module_name: str, 
        class_name: str, 
        keyword: str, 
        headless: bool = False, 
        add_setup_blocker: bool = False, 
        **kwargs) -> list[Any]:
    from playwright.async_api import async_playwright

    module = importlib.import_module(module_name)
    parser_cls = getattr(module, class_name)

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            channel="chrome", 
            headless=headless, 
            args=DEFAULT_LAUNCH_ARGS)
        try:
            parser = parser_cls(
                keyword, 
                browser, 
                add_setup_blocker)
            result = await parser.parse()
            return result
        finally:
            await browser.close()


class ParseCitilink:
    @staticmethod
    async def get_cards_by_placeholder(
        keyword: str, 
        headless: bool = False, 
        add_setup_blocker: bool = False, 
        **kwargs):
        return await _run_parser(
            "parsers.citilink", 
            "ParseCitilink", 
            keyword, 
            headless=headless,
            add_setup_blocker=add_setup_blocker, 
            **kwargs)


class ParseDNS:
    @staticmethod
    async def get_cards_by_placeholder(
        keyword: str, 
        headless: bool = False,
        add_setup_blocker: bool = False,
        **kwargs):
        return await _run_parser(
            "parsers.dns", 
            "ParseDNS", 
            keyword, 
            headless=headless,
            add_setup_blocker=add_setup_blocker,
            **kwargs)


class ParseOzon:
    @staticmethod
    async def get_cards_by_placeholder(
        keyword: str, 
        headless: bool = False, 
        add_setup_blocker: bool = False,
        **kwargs):
        return await _run_parser(
            "parsers.ozon", 
            "ParseOZON", 
            keyword, 
            headless=headless, 
            add_setup_blocker=add_setup_blocker,
            **kwargs)


class ParseAvito:
    @staticmethod
    async def get_cards_by_placeholder(
        keyword: str, 
        headless: bool = False, 
        add_setup_blocker: bool = False,
        **kwargs):
        return await _run_parser(
            "parsers.avito", 
            "ParseAvito", 
            keyword, 
            headless=headless, 
            add_setup_blocker=add_setup_blocker,
            **kwargs)


class ParseBit28:
    @staticmethod
    async def get_cards_by_placeholder(
        keyword: str, 
        headless: bool = False, 
        add_setup_blocker: bool = False,
        **kwargs):
        return await _run_parser(
            "parsers.bit28", 
            "ParseBit28", 
            keyword, 
            headless=headless, 
            add_setup_blocker=add_setup_blocker,
            **kwargs)


__all__ = ["ParseCitilink", "ParseDNS", "ParseOzon", "ParseAvito", "ParseBit28"]
