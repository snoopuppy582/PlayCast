import asyncio
from playwright import async_api
import random
from playwright.async_api import Locator

def get_UserAgent():
    ua_list = [
        # Windows 10
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.60 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.78 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.118 Safari/537.36",
        # Windows 11
        "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.60 Safari/537.36",
        "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.91 Safari/537.36"
    ]
    return random.choice(ua_list)

async def slow_scroll(page):
    await page.evaluate("""
        async () => {
            const delay = ms => new Promise(r => setTimeout(r, ms));

            const step = 500;

            while (true) {
                const scrollHeight = document.body.scrollHeight;
                const currentPosition = window.scrollY + window.innerHeight;

                if (currentPosition >= scrollHeight) {
                    break;
                }

                window.scrollBy(0, step);
                await delay(200);  // можно уменьшить/увеличить при необходимости
            }
        }
    """)

def clearPrice(price: str) -> str:
    price = price.replace("\xa0", "").replace("\u2009", "").replace("₽", "").strip()
    return price

async def human_type(locator: Locator, text: str):
    await locator.page.wait_for_timeout(random.randint(200, 500))
    await locator.press_sequentially(text, delay=random.randint(80, 150))

async def is_in_viewport(element) -> bool:
    return await element.evaluate("""el => {
        const rect = el.getBoundingClientRect();
        return (
            rect.top >= 0 &&
            rect.bottom <= (window.innerHeight || document.documentElement.clientHeight)
        );
    }""")