import requests
import pandas as pd
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from datetime import datetime

def get_votings(term, voting_number):
    url = f"https://api.sejm.gov.pl/sejm/term{term}/votings/{voting_number}"
    response = requests.get(url)
    return response.json()

def get_vote_datails(term, voting_number, vote_number):
    url = f"https://api.sejm.gov.pl/sejm/term{term}/votings/{voting_number}/{vote_number}"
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
    terms = [9]
# Tworzymy nowy arkusz Excela
    wb = Workbook()
    ws = wb.active

# Dodajemy nagłówki do arkusza
    headers = ["Term", "Print Number", "Title", "Date", "Załączniki"]
    ws.append(headers)

    for term in terms:
        for i in range(0, 2):
            votings_data = get_votings(term, i)
            print(votings_data)

            for voting in votings_data:
                voting_details = get_vote_datails(term, i, voting.get("votingNumber"))
                print(voting_details.get("topic"))
                # additional_prints = print_details.get("additionalPrints")
                # print(additional_prints)
                # data_to_add = [term, print_details.get("number"),
                #                print_details.get("title"),
                #                print_details.get("documentDate"),
                #                str(print_details.get("attachments")),
                #                ]
                #
                # create_excel(ws, data_to_add)
                # wb.save("output.xlsx")
