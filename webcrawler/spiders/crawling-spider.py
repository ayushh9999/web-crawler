from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor


class crawlingSpider(CrawlSpider):
    name = 'ayush-crawler'
    # Restrict the crawl to the Books to Scrape domain.
    allowed_domains = ['toscrape.com']
    # Start from the main books page and follow category and book links from there.
    start_urls = ['http://books.toscrape.com/']
    
    # First rule follows category pages, second rule visits book pages and sends them to parse_item.
    rules = (
        Rule(LinkExtractor(allow = 'catalogue/category')),
        Rule(LinkExtractor(allow = 'catalogue', deny = 'category'), callback = 'parse_item')
    )
    
    def parse_item(self, response):
        # Pull the book title, price, and availability from each book detail page.
        yield {
            'title': response.css('div.product_main h1::text').get(),
            'price': response.css('p.price_color::text').get(),
            'availability': response.css('p.availability::text').get().replace('\n', '').replace('  ', '')  
        }
    
    