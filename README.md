# Web Crawler

This is a small [Scrapy](https://scrapy.org/) project that crawls [Books to Scrape](http://books.toscrape.com/) and exports book data to JSON.

## What it collects

- Book title
- Book price
- Book availability

## Project Structure

- `scrapy.cfg` - Scrapy project configuration
- `webcrawler/` - main Scrapy package
- `webcrawler/spiders/crawling-spider.py` - the crawler spider
- `output.json` - sample exported crawl output

## Requirements

- Python 3.10+ recommended
- Scrapy

## Install

Install Scrapy with pip:

```bash
pip install scrapy
```

## Run the crawler

From the project root, run:

```bash
scrapy crawl ayush-crawler -O output.json
```

The `-O` flag overwrites `output.json` with the latest crawl results.

## Notes

- The spider follows category pages and then visits each book detail page.
- `ROBOTSTXT_OBEY` is enabled and the crawl is rate-limited to be polite.
- The generated JSON file uses UTF-8 encoding.