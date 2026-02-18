import scrapy
from scrapy.http import Response
from pathlib import Path


class WorkuaSpider(scrapy.Spider):
    name = "workua"
    allowed_domains = ["work.ua"]
    start_urls = ["https://work.ua"]


    def parse(self, response: Response):

        # 1. знаходимо всі вакансії на сторінці
        vacancies = response.css("div.card")

        for vacancy in vacancies:
            link = vacancy.css("h2 a::attr(href)").get()
            if link:
                yield response.follow(link, callback=self.parse_vacancy)

        # 2. наступна сторінка
        next_page = response.css("a[rel='next']::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_vacancy(self, response: Response):

        title = response.css("h1::text").get()
        company = response.css(".text-muted a::text").get()
        description = " ".join(response.css("#job-description *::text").getall())

        yield {
            "title": title,
            "company": company,
            "description": description,
            "url": response.url
        }
