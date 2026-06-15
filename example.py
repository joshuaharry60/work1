import scrapy


class ExampleSpider(scrapy.Spider):
    name = "example"
    allowed_domains = ["artizansquare.com"]
    start_urls = ["https://artizansquare.com"]

    def parse(self, response):
        pass
