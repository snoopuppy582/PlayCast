from parsers.base import Parse
from data.config import DNS_URL, SearchPlaceholders
import random
from datetime import datetime, timezone
from common.utils import clearPrice

class ParseDNS(Parse):
    async def parse(self):

        if not self.context:
            await self.init_context(use_real_chrome=False)

        assert self.context is not None

        await self.context.add_cookies([{
            "name": "city_path",
            "value": "moscow",
            "domain": ".dns-shop.ru",
            "path": "/"
        }])
        self.page = await self.context.new_page()

        if self.add_setup_blocker == True:
            await self._setup_blocker()

        await self._try_load_page(DNS_URL)

        await self._search_enter(SearchPlaceholders.DNS.value)
        await self.page.wait_for_timeout(2000)

        previous_count = 0
        while True:
            await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await self.page.wait_for_timeout(1500)

            current_count = await self.page.locator("div[data-id='product']").count()
            if current_count == previous_count:
                break
            previous_count = current_count

        cards = await self.page.locator("div[data-id='product']").all()
        result = []

        for card in cards:
            title_name = card.locator("a.catalog-product__name")

            name = await title_name.get_attribute("title")
            href = await title_name.first.get_attribute("href")
            price_locator = card.locator(".product-buy__price")

            if await price_locator.count() == 0:
                continue
            
            price = await price_locator.first.inner_text()

            if name:
                result.append({
                    "site": "DNS",
                    "name": name.strip(),
                    "price": clearPrice(price),
                    "url": str(href) if str(href).startswith("http") else f"{DNS_URL}{href}",
                    "time_parse": datetime.now(timezone.utc).isoformat(),
                })

        if len(result) == 0:
            print("Парсер ДНС, не смог корректно отработать")
        else:
            print("Парсер ДНС отработал.")

        return result