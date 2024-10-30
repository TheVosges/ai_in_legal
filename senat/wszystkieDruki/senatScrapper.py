import requests
from bs4 import BeautifulSoup
import os
from openpyxl import Workbook
import pandas as pd

#  https://www.senat.gov.pl/download/gfx/senat/pl/senatdruki/10589/druk/1337.pdf
# https://www.senat.gov.pl/prace/druki/
global_url = 'https://www.senat.gov.pl'
headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.102 Safari/537.36'}

def createFolder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

def download_druki(kadencja, wb, ws):
    # Utwórz folder dla danej kadencji, jeśli nie istnieje
    folder_path = f"Kadencja_{kadencja}"
    createFolder(folder_path)

    # Pobierz stronę internetową
    url = f"https://www.senat.gov.pl/prace/druki/?kadencja={kadencja}&pp=100000"
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        table = soup.find('table')
        if table:
            # Extract data from the table
            rows = table.find_all('tr')
            for row_index, row in enumerate(rows, start=1):
                # Extract data from each row
                cells = row.find_all(['th', 'td'])
                for cell_index, cell in enumerate(cells, start=1):
                    # Check if the cell contains a link
                    link = cell.find('a')
                    if link and link.get('title'):
                        # Write link text and URL to Excel
                        ws.cell(row=row_index, column=cell_index, value=global_url + link.get('href'))
                    else:
                        # Write cell data to Excel
                        ws.cell(row=row_index, column=cell_index, value=cell.text.strip())
                        if link:
                            ws.cell(row=row_index, column=cell_index).hyperlink = link.get('href')

            #Add new column at the end cotaining the hyperlink from id
            row_index = 2
            for row in ws.iter_rows(min_row=2):
                if row_index == 2:
                    ws.cell(row=1, column=len(row) + 1, value="Link do ustawy")
                if row[0].hyperlink.target:
                    ws.cell(row=row_index, column=len(row)+1, value=global_url + row[0].hyperlink.target)
                row_index += 1

            wb.save("table_data.xlsx")
        else:
            print("No table found in the HTML content.")
    else:
        print("Nie można pobrać strony.")

# Wybierz kadencję
if __name__ == "__main__":
    kadencje = [11, 10, 9]
    wb = Workbook()
    ws = wb.active

    for kadencja in kadencje:
        ws = wb.create_sheet(title=str(kadencja))
        download_druki(kadencja, wb, ws)
