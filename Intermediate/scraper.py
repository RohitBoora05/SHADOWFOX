import requests
from bs4 import BeautifulSoup

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

all_books = []

for page in range(1,51):
    print(f"Scraping Page {page}")
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.content,"lxml")

    books = soup.find_all("article", class_ = "product_pod")

    for book in books:
     title = book.h3.a["title"]
     price = book.find("p", class_="price_color").text
     rating = book.find("p", class_= "star-rating")["class"][1]

     all_books.append({
        "title":title,
        "price":price,
        "rating":rating
    })

print("total books scraped",len(all_books))
