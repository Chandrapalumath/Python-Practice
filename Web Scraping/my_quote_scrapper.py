from bs4 import BeautifulSoup
import requests
import logging

logging.basicConfig(level=logging.INFO)

class GetQuotes:
    def __init__(self):
        self.data = []
        

    def quote_setter(self, page):
        self.soup = BeautifulSoup(page, 'html.parser')
        locator = 'div.quote'
        quote_locator = 'span.text'
        dataList = self.soup.select(locator)
        if dataList:
            for data in dataList:
                quote = data.select_one(quote_locator).string
                author = data.find('small',{'class':"author"}).string
                self.data.append(f"{quote} — by {author}")
            return True
        else:
            return False

    def quote_generator(self):
        for item in self.data:
            yield item


g = GetQuotes()
logging.info('Page Loading Started')
for page in range(0,100):
    if(page == 0):
        responseData = requests.get('https://quotes.toscrape.com/')
        logging.info('Page 0 Loaded')
    else:
        url = f'https://quotes.toscrape.com/page/{page}'
        responseData = requests.get(url)
        if responseData.status_code != 200: 
            logging.info('Completed')
            break
        logging.info(f'Page {page} loaded successfully')
    boolval = g.quote_setter(responseData.content)
    if not boolval:
        logging.info('Completed')
        break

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
