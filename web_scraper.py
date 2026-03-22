import requests 
from bs4 import BeautifulSoup
import csv
url="https://news.ycombinator.com" 
response=requests.get(url)
soup=BeautifulSoup(response.text,"html.parser")
titles=soup.find_all("span",class_="titleline")
with open("news_titles_links.csv","w",newline="",encoding="utf-8") as file:
    writer=csv.writer(file)
    writer.writerow(["title","link"])
    for title in titles:
        link=title.find("a")["href"]
        writer.writerow([title.text,link])
print("les titres et les liens ont été enregistrés dans news_titles.csv")