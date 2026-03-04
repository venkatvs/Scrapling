from scrapling.spiders import Spider, Response


class QuotesSpider(Spider):
    name = "quotes_demo"
    start_urls = ["https://quotes.toscrape.com/"]
    concurrent_requests = 5

    async def parse(self, response: Response):
        for quote in response.css(".quote"):
            yield {
                "text": quote.css(".text::text").get(),
                "author": quote.css(".author::text").get(),
            }

        next_page = response.css(".next a")
        if next_page:
            href = next_page[0].attrib["href"]
            yield response.follow(href)


if __name__ == "__main__":
    result = QuotesSpider().start()
    print(f"Scraped {len(result.items)} quotes")
    result.items.to_json("quotes.json")

