# this project is web scraoing of a web site called bookks to scrape this a static web site . this is only for practice purpose. we will be appliying our knowledge of beautifulsoup.

import time
from bs4 import BeautifulSoup
import requests
from pathlib import Path


def pages(page_no):
    url = f'https://books.toscrape.com/catalogue/page-{page_no}.html'

    html_text = requests.get(url).text
    #  print(html_text) 
    # everyting good till now

    soup = BeautifulSoup(html_text,'lxml')

    products= soup.find('div',class_='col-sm-8 col-md-9')

    head_title = products.find('div',class_='page-header action')

    section_books = products.find('ol',class_='row')

    books = section_books.find_all('li',class_='col-xs-6 col-sm-4 col-md-3 col-lg-3')

    print(head_title.h1.text)
    print('')
    
    for book in books:
     title_link = book.h3.a

     name = title_link.text.strip()

    #   strip() removes extra spaces, tabs, and newlines around the extracted text so the output is cleaner and easier to read

     more_info = book.find('div',class_='product_price')

     price = more_info.find('p',class_='price_color').text.strip()

     link = title_link['href']
    
     print(f'{name}')
     print(f'{price}')
     print(f'{link}')
     print('In Stock')
     print('')

def looping_pages():
   for page_no in range(1,51):
      pages(page_no)


if __name__ == '__main__':
   while True:
      looping_pages()
      break




    


    




