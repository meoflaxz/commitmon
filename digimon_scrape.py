from bs4 import BeautifulSoup
import requests

url = 'https://humulos.com/digimon/dm20/list/'
page = requests.get(url)

soup = BeautifulSoup(page.content, "html.parser")

results = soup.find_all(class_="digimon_row")

digimon_list = []

for row in results:
    cells = row.find_all('td')

    digimon = {
            'id': cells[0].get_text(strip=True),
            'name' : cells[2].get_text(strip=True),
            'level' : cells[3].get_text(strip=True),
            'attribute' :cells[4].get_text(strip=True),
            'family' : cells[5].get_text(strip=True),
            'power' : cells[7].get_text(strip=True)
    }
    print(digimon)
    # print(cells[0], cells[1], cells[2])
    # print(cells[0])