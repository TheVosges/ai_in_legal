import pandas as pd
from openpyxl import Workbook
# import requests
# from bs4 import BeautifulSoup
# import time
# import mullvad

file_path = "results10.xlsx"
headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.217 Safari/537.36'}
global_url = "https://www.sejm.gov.pl"
# mullvad.changeVPN()

# def findAnalysisUrl(url):
#     try:
#         response = requests.get(url)
#         response.raise_for_status()
#         soup = BeautifulSoup(response.content, 'html.parser')
#
#         # Enhanced selector using more specific attributes for accuracy:
#         link = soup.find('a', text="Ekspertyzy i opinie Biura Analiz Sejmowych", href=True)
#         submit_button = soup.find('button', {'id': 'jar', 'type': 'button', 'text': 'submit'})
#         if submit_button:
#             return "ROBOT_ERROR"
#         return link['href'] if link else None
#
#     except requests.exceptions.RequestException as e:
#         print(f"Error occurred while fetching the page: {e}")
#         return "ROBOT_ERROR"

def split_in_half(string):
  mid = len(string) // 2
  return string[:mid]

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
                selected_columns = ["Nr druku", "Tytuł", "Link procesu legislacyjnego", "Link do treści ustawy", "Link do analiz sejmowych"]
                for index, row in df.iterrows():
                    tries = 3
                    print(str(row[0]))
                    if row_index == 2:
                        ws.cell(row=1, column=1, value=str(selected_columns[0]))
                        ws.cell(row=1, column=2, value=str(selected_columns[1]))
                        ws.cell(row=1, column=3, value=str(selected_columns[2]))
                        ws.cell(row=1, column=4, value=str(selected_columns[3]))
                        ws.cell(row=1, column=5, value=str(selected_columns[4]))
                    ws.cell(row=row_index, column=1, value=str(row[0]))
                    ws.cell(row=row_index, column=2, value=row[1])
                    ws.cell(row=row_index, column=3, value=row[2])
                    ws.cell(row=row_index, column=4, value=row[3])
                    kadencja = str(row[0]).split("/")[0]
                    id_druku = str(row[0]).split("/")[1]
                    if id_druku.find("-") != -1:
                        id_druku = split_in_half(id_druku.split("-")[0])
                    url_final = f"https://www.sejm.gov.pl/sejm{kadencja}.nsf/opinieBAS.xsp?nr={id_druku}"
                    ws.cell(row=row_index, column=5, value=url_final)
                    row_index+=1
                    wb.save("analizy10.xlsx")
except FileNotFoundError:
    print(f"File {file_path} not found.")
except Exception as e:
    print("An error occurred:", e)
