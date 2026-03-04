from scrapling.fetchers import Fetcher


def main() -> None:
    page = Fetcher.get("https://quotes.toscrape.com/")
    quotes = page.css(".quote .text::text").getall()

    for i, quote in enumerate(quotes, start=1):
        print(f"{i}. {quote}")


if __name__ == "__main__":
    main()

