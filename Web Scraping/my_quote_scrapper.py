from bs4 import BeautifulSoup
import requests

page_content = requests.get('https://quotes.toscrape.com/').content

class GetQuotes:
    def __init__(self, page):
        self.soup = BeautifulSoup(page, 'html.parser')

    def quote_generator(self):
        locator = 'div.quote'
        quote_locator = 'span.text'
        dataList = self.soup.select(locator)
        for data in dataList:
            quote = data.select_one(quote_locator).string
            author = data.find('small',{'class':"author"}).string
            yield f"{quote} — by {author}"


g = GetQuotes(page_content)
quotes = g.quote_generator()

while True:
    user = input("Type 'next' for a quote or 'exit': ").lower()

    if user == "next":
        try:
            print(next(quotes))
        except StopIteration:
            print("No more quotes!")
            break
    elif user == "exit":
        break
