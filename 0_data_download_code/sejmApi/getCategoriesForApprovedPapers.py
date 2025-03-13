import requests
from openpyxl import Workbook
import json
from tqdm import tqdm
import time

akty = [
    {"actsCount":92837,"code":"DU","name":"Dziennik Ustaw","shortName":"Dz.U.",
     "years":[2024, 2025]},
    {"actsCount":63396,"code":"MP","name":"Monitor Polski","shortName":"M.P.",
     "years":[2024, 2025]}]

def get_acts_list(acta, year):
    url = f"http://api.sejm.gov.pl/eli/acts/{acta}/{year}"
    print(url)
    response = requests.get(url)
    return json.loads(response.content)

def get_acts_details(ELI):
    url = f"http://api.sejm.gov.pl/eli/acts/{ELI}"
    response = requests.get(url)
    return json.loads(response.content)

if __name__ == "__main__":
    years = [2024, 2025]
# Tworzymy nowy arkusz Excela
    wb = Workbook()
    ws = wb.active

# Dodajemy nagłówki do arkusza
    headers = ["Id", "ELI", "Title", "Date", "Status", "textHTML", "textPDF", "Type", "Keywords", "DownloadURL"]
    ws.append(headers)

    for year in years:
        list = get_acts_list("DU", year).get("items")
        for print_details in tqdm(list, desc="Processing", unit="item"):
            ELI = print_details.get("ELI")
            try:
                details = get_acts_details(ELI)
                text_pdf_url = f"http://api.sejm.gov.pl/eli/acts/{ELI}/text.pdf"

                data_to_add = [print_details.get("address"),
                               print_details.get("ELI"),
                               print_details.get("title"),
                               print_details.get("changeDate"),
                               print_details.get("status"),
                               print_details.get("textHTML"),
                               print_details.get("textPDF"),
                               print_details.get("type"),
                               str(details.get("keywords")),
                               text_pdf_url
                               ]
                ws.append(data_to_add)
            except Exception as e:
                print(f"Error with {ELI}: {e}")
                time.sleep(20)
                details = get_acts_details(ELI)
                text_pdf_url = f"http://api.sejm.gov.pl/eli/acts/{ELI}/text.pdf"

                data_to_add = [print_details.get("address"),
                               print_details.get("ELI"),
                               print_details.get("title"),
                               print_details.get("changeDate"),
                               print_details.get("status"),
                               print_details.get("textHTML"),
                               print_details.get("textPDF"),
                               print_details.get("type"),
                               str(details.get("keywords")),
                               text_pdf_url
                               ]
                ws.append(data_to_add)

            wb.save("przyjeteUstawyCategoires2025.xlsx")
