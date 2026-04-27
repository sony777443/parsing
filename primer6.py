from bs4 import BeautifulSoup
import requests

response = requests.get('https://www.securitylab.ru/news/572046.php')
soup = BeautifulSoup(response.text)
article = soup.find_all(class_="class=article-card-details")
s = soup.find("h1")
for i in article:
    j = i.find_all("time")
    if j:
        print(j)

print(soup)
print(response.status_code)
print(article)
print (s)
