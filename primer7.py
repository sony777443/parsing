from bs4 import BeautifulSoup
import requests
with open('test.html', 'r' , encoding='windows-1251') as file:
    soup = BeautifulSoup(file, 'lxml')
    title = soup.find("h1")
    print(title.text)