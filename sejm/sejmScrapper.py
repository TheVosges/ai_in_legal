import requests
from bs4 import BeautifulSoup
import os
from openpyxl import Workbook
import pandas as pd
import time

headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.217 Safari/537.36'}
global_url = "https://www.sejm.gov.pl"

def createData(kadencja, wb, ws):
    # Pobierz stronę internetową
    last_row_index = 1
    for page in range(1,100):
        time.sleep(3)
        print(f"{kadencja} : {page}")
        url = f"https://www.sejm.gov.pl/sejm{kadencja}.nsf/proces.xsp?page={page}"
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            table = soup.find('table')
            if table:
                # Extract data from the table
                rows = table.find_all('tr')
                if len(rows) > 1:
                    for row_index, row in enumerate(rows, start=1):
                        if row.text.find("drukuTytułAdres") != -1 and last_row_index != 1:
                            continue
                        last_row_index = max(row_index, last_row_index)
                        # Extract data from each row
                        cells = row.find_all(['th', 'td'])
                        for cell_index, cell in enumerate(cells, start=1):
                            link = cell.find('a')
                            ws.cell(row=last_row_index, column=cell_index, value=cell.text.strip())
                            if link:
                                ws.cell(row=last_row_index, column=cell_index).hyperlink = link.get('href')
                        last_row_index+=1
                    wb.save("table_data10.xlsx")
                else:
                    break
            else:
                print("No table found in the HTML content.")
                break
        else:
            print("Nie można pobrać strony.")
            break
    row_index = 2
    for row in ws.iter_rows(min_row=2):
        if row_index == 2:
            ws.cell(row=1, column=len(row) + 1, value="Link procesu legislacyjnego")
            ws.cell(row=1, column=len(row) + 2, value="Link do adresu publikacji")
        if row[1].hyperlink:
            ws.cell(row=row_index, column=len(row) + 1, value=global_url + row[1].hyperlink.target)
        if row[2].hyperlink:
            ws.cell(row=row_index, column=len(row) + 2, value=row[2].hyperlink.target)
        row_index += 1
    wb.save("table_data10.xlsx")

# Wybierz kadencję
if __name__ == "__main__":
    kadencje = [7, 8, 9, 10]
    wb = Workbook()
    ws = wb.active

    for kadencja in kadencje:
        ws = wb.create_sheet(title=str(kadencja))
        createData(kadencja, wb, ws)
