import requests
import pandas as pd
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from datetime import datetime

def get_print_details(term, print_number):
    url = f"https://api.sejm.gov.pl/sejm/term{term}/prints/{print_number}"
    print(url)
    print("")
    response = requests.get(url)
    return response.json()

def download_attachment(term, print_number, attachment_name):
    url = f"https://api.sejm.gov.pl/sejm/term{term}/prints/{print_number}/{attachment_name}"
    response = requests.get(url)
    with open(f"{print_number}_{attachment_name}", "wb") as file:
        file.write(response.content)

def create_excel(ws, data):
    # Dodajemy wiersz z danymi do arkusza
    ws.append(data)

if __name__ == "__main__":
    terms = [10, 9, 8]
# Tworzymy nowy arkusz Excela
    wb = Workbook()
    ws = wb.active

# Dodajemy nagłówki do arkusza
    headers = ["Term", "Print Number", "Title", "Date", "Załączniki"]
    ws.append(headers)

    for term in terms:
        url = f"https://api.sejm.gov.pl/sejm/term{term}/prints"
        response = requests.get(url)
        prints_data = response.json()
        for print_number in prints_data:
            print_details = get_print_details(term, print_number.get("number"))
            additional_prints = print_details.get("additionalPrints")
            additional_prints_list = []
            if (additional_prints):
                for item in additional_prints:
                    title = item.get("title")
                    attachments = str(item.get("attachments"))
                    additional_prints_list.append(title)
                    additional_prints_list.append(attachments)
            data_to_add = [term, print_details.get("number"),
                           print_details.get("title"),
                           print_details.get("documentDate"),
                           str(print_details.get("attachments"))
                           ]
            data_to_add = data_to_add + additional_prints_list

            create_excel(ws, data_to_add)
            wb.save("output.xlsx")
