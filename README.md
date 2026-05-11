# Web Crawler

<p align="center">
	<img src="https://img.shields.io/badge/Scrapy-Crawler-00A67D?style=for-the-badge&logo=scrapy&logoColor=white" alt="Scrapy badge">
	<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python badge">
	<img src="https://img.shields.io/badge/Target-Books%20to%20Scrape-111827?style=for-the-badge" alt="Books to Scrape badge">
</p>

A small [Scrapy](https://scrapy.org/) project that crawls [Books to Scrape](http://books.toscrape.com/) and exports book data to JSON.

## ✨ What it collects

- Book title
- Book price
- Book availability

## 🧩 Project Structure

- `scrapy.cfg` - Scrapy project configuration
- `webcrawler/` - main Scrapy package
- `webcrawler/spiders/crawling-spider.py` - the crawler spider
- `output.json` - sample exported crawl output

## ⚙️ Requirements

- Python 3.10+ recommended
- Scrapy

## 📦 Install

Install Scrapy with pip:

```bash
pip install scrapy
```

## 🚀 Run the crawler

From the project root, run:

```bash
scrapy crawl ayush-crawler -O output.json
```

The `-O` flag overwrites `output.json` with the latest crawl results.

## 📝 Notes

- The spider follows category pages and then visits each book detail page.
- `ROBOTSTXT_OBEY` is enabled and the crawl is rate-limited to be polite.
- The generated JSON file uses UTF-8 encoding.