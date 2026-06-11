import csv
from requests_html import HTMLSession

session = HTMLSession()

r = session.get('https://python.org/')

links = r.html.find("a")

with open("python_links.csv","w",newline="",encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Text", "URL"])

    for link in links:
        text = link.text
        href = link.attrs.get("href", "")
        writer.writerow([text, href])

print("CSV file created: python_links.csv")
