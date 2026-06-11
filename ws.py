from bs4 import BeautifulSoup
with open ("file.html","r") as f:
    html_doc = f.read()

soup = BeautifulSoup(html_doc,'html.parser')

print(soup.prettify())

print(soup.title.text)