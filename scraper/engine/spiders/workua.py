import scrapy


class WorkuaSpider(scrapy.Spider):
    name = "workua"
    allowed_domains = ["work.ua"]
    start_urls = ["https://www.work.ua/jobs-python/"]

    def parse(self, response):
        vacancies = response.css("div.job-link")

        for vacancy in vacancies:
            link = vacancy.css("a.cut-top::attr(href)").get()
            if link and "/jobs/" in link:
                yield response.follow(link, callback=self.parse_job)

        next_page = response.css("a[rel='next']::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_job(self, response):
        yield {
            "title": response.css("h1::text").get(),
            "company": response.css(".company::text").get(),
            "location": response.css(".location::text").get(),
            "experience": response.css(".exp::text").get(),
            "description": " ".join(response.css(".text *::text").getall()),
            "date": response.css(".date::text").get(),
            "url": response.url
        }
