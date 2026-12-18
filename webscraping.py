import requests
import pandas as pd
from bs4 import BeautifulSoup
import sys

sys.stdout.reconfigure(encoding='utf-8')

response = requests.get("https://books.toscrape.com/")
response.encoding = 'utf-8'
# print(response)

soup = BeautifulSoup(response.text, 'html.parser')
# print(soup)

names = soup.find_all('a', title=True)
# print(names)

name = []
for i in names[0:10]:
    result = i["title"]
    name.append(result)
# print(name)

prices = soup.find_all("p", class_="price_color")
# print(prices)

price = []
for i in prices[0:10]:
    result = i.get_text()
    price.append(result)
# print(price)

result = [float(i.replace("£", "")) for i in price]
# print(result)

images = soup.find_all("img", class_ = "thumbnail")
# print(images)

image = []
for i in images[0:10]:
    data = i['src']
    image.append(data)
# print(image)

sample = "https://books.toscrape.com/"

result_2 = [sample+i for i in image]
# print(result_2)


df = pd.DataFrame()
print(df)

df["NAMES"] = name
df["PRICES"] = result
df["images"] = result_2
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_colwidth', 50)
pd.set_option('display.expand_frame_repr', False)

print(df)

df.to_csv("books.csv")