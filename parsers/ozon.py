from parsers.base import Parse
from data.config import OZON_URL, SearchPlaceholders
import random
from datetime import datetime, timezone
from common.utils import clearPrice

class ParseOZON(Parse):
    async def parse(self):
        if not self.context:
            await self.init_context(use_real_chrome=False)

        assert self.context is not None

        self.page = await self.context.new_page()

        if self.add_setup_blocker == True:
            await self._setup_blocker()

        await self._try_load_page(OZON_URL)

        await self.page.wait_for_timeout(2000 + random.randint(500, 1500))
        await self.page.mouse.move(
            random.randint(300, 900),
            random.randint(200, 600)
        )

        await self._search_enter(SearchPlaceholders.OZON.value)

        await self.page.wait_for_timeout(2000)

        current_url = self.page.url
        if "gpuseries=" not in current_url:
            filtered_url = current_url + "&gpuseries=101304971"
            await self.page.goto(filtered_url, wait_until="domcontentloaded")
        
        await self.page.wait_for_timeout(random.randint(1000, 2000))

        seen = set()
        result = []

        while True:
            stop = self.page.get_by_text("Возможно, вам понравится", exact=True)
            if await stop.count() > 0:
                break

            cards = await self.page.locator("div[class*='tile-root']").all()

            for card in cards:
                name_el = card.locator("span.tsBody500Medium")
                price_el = card.locator("span.tsHeadline500Medium")
                href_el = card.locator("a[href*='/product/']")

                if await name_el.count() == 0 or await price_el.count() == 0:
                    continue

                name = (await name_el.first.inner_text()).strip()
                price = (await price_el.first.inner_text())
                href = await href_el.first.get_attribute("href")

                if name and name not in seen and self.keyword.lower() in name.lower():
                    seen.add(name)
                    result.append({
                        "site": "Ozon",
                        "name": name,
                        "price": clearPrice(price),
                        "url": str(href) if str(href).startswith("http") else f"{OZON_URL}{href}",
                        "time_parse": datetime.now(timezone.utc).isoformat(),
                    })
            await self.page.mouse.wheel(0, 700)
            await self.page.wait_for_timeout(500)

        if len(result) == 0:
            print("Парсер Озон, не смог корректно отработать")
        else:
            print("Парсер Озон отработал.")
        
        return result