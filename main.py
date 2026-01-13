import requests
import bs4

url = "https://news.mail.ru/media/522/"

data = requests.get(url)

soup = bs4.BeautifulSoup(data.text, 'html.parser')

news_lent = soup.find('div', class_='d6050750fd')

print(news_lent.text)


