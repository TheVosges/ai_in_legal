import pandas as pd
from openpyxl import Workbook
import requests
from bs4 import BeautifulSoup
import time
import mullvad

file_path = "merged.xlsx"
headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.217 Safari/537.36'}
global_url = "https://www.sejm.gov.pl"
# mullvad.changeVPN()

def checkProcess(url):
    link = None
    text = None
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            ul_elements = soup.find_all('ul')
            if ul_elements:
                for ul in ul_elements:
                    li_elements = ul.find_all('li')
                    if li_elements:
                        for li in li_elements:
                            if li.text.find("Stanowisko Senatu") != -1:
                                p_elements = li.find_all('p')
                                if p_elements:
                                    for p in p_elements:
                                        links = p.find_all('a')
                                        if links:
                                            if len(links) == 1:
                                                link = links[0].get('href')
                                        if p.text.find("popraw") != -1:
                                            text = p.text
            else:
                print("Banned from Sejm page")
                return "NOTFOUND", None
        return text, link
    except Exception as e:
        print(e)
        return "NOTFOUND", None

try:
    wb = Workbook()
    ws = wb.active
    with pd.ExcelFile(file_path) as xls:
        row_index = 2
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name)
            print(f"Sheet Name: {sheet_name}")
            if df.empty:
                print("The sheet is empty.")
            else:
                selected_columns = ["Nr druku", "Tytuł", "Link procesu legislacyjnego", "Link do treści ustawy",
                                    "Stanowisko senatu", "Link do druku stanowiska senatu", "Link do poprawek senatu"]
                for index, row in df.iterrows():
                    tries = 3
                    print(str(row[0]))
                    if row_index == 2:
                        ws.cell(row=1, column=1, value=str(selected_columns[0]))
                        ws.cell(row=1, column=2, value=str(selected_columns[1]))
                        ws.cell(row=1, column=3, value=str(selected_columns[2]))
                        ws.cell(row=1, column=4, value=str(selected_columns[3]))
                        ws.cell(row=1, column=5, value=str(selected_columns[4]))
                        ws.cell(row=1, column=6, value=str(selected_columns[5]))
                    time.sleep(2)
                    failed = True
                    while failed:
                        senat_result, link_do_druku_senatu = checkProcess(str(row[3]))
                        if senat_result == "NOTFOUND":
                            # mullvad.changeVPN()
                            time.sleep(2)
                            tries -=1
                            if tries == 0:
                                failed = False
                        failed = False
                        ws.cell(row=row_index, column=1, value=str(row[0]))
                        ws.cell(row=row_index, column=2, value=row[1])
                        ws.cell(row=row_index, column=3, value=row[3])
                        kadencja = str(row[0]).split("/")[0]
                        id_druku = str(row[0]).split("/")[1]
                        druk = f"https://www.sejm.gov.pl/sejm{kadencja}.nsf/druk.xsp?nr={id_druku}"
                        ws.cell(row=row_index, column=4, value=druk)
                        ws.cell(row=row_index, column=5, value=senat_result)
                        if link_do_druku_senatu != None:
                            ws.cell(row=row_index, column=6, value="https://www.sejm.gov.pl/" + str(link_do_druku_senatu))
                        row_index+=1
                        wb.save("results.xlsx")
except FileNotFoundError:
    print(f"File {file_path} not found.")
except Exception as e:
    print("An error occurred:", e)
