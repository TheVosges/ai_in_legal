import pandas as pd
import os
import requests
import time
import json
from bs4 import BeautifulSoup
import sejm.mullvad as mullvad

file_path = "../../sejm/results_final.xlsx"
dest_path = "../../1_datasets/PPO2/"
headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.102 Safari/537.36'}

def fileExists(file_path):
    return os.path.exists(file_path)

def createFolder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

def downloadFile(url, save_path, file_id):
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        target_link = soup.find('a', text=file_id + ".pdf")
        if target_link:
            file = requests.get(target_link.get('href'), headers=headers)
            if file.status_code == 200:
                with open(save_path + ".pdf", 'wb') as f:
                    f.write(file.content)
                print(f"File downloaded successfully at: {save_path}")
                return True
        target_link2 = soup.find('a', text=file_id + ".docx")
        if target_link2:
            file = requests.get(target_link2.get('href'), headers=headers)
            if file.status_code == 200:
                with open(save_path + ".docx", 'wb') as f:
                    f.write(file.content)
                print(f"File downloaded successfully at: {save_path}")
                return True
        return False
    else:
        print(f"Failed to download file from {url}")
        return False

FALSE_CASE_STRING = "bez_poprawek"
TRUE_CASE_STRING = "z_poprawkami"

def mapAnswer(text):
    mapa = {
        "Nie wniósł poprawek": FALSE_CASE_STRING,
        "wniósł poprawkę": TRUE_CASE_STRING,
        "Wniósł poprawki": TRUE_CASE_STRING
    }
    return mapa.get(text)


annotations = {}
with open(dest_path + "anns.json") as json_file:
    annotations = json.load(json_file)

try:
    with pd.ExcelFile(file_path) as xls:
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name)
            print(f"Sheet Name: {sheet_name}")
            if df.empty:
                print("The sheet is empty.")
            else:
                createFolder(dest_path + FALSE_CASE_STRING)
                createFolder(dest_path + TRUE_CASE_STRING)
                for index, row in df.iterrows():
                    tries = 3
                    while True and tries != 0:
                        id_druku = row["Nr druku"]
                        url_druku = row["Link do treści ustawy"]
                        print(f"{id_druku} : {url_druku}")
                        try:
                            if row["Nr druku"] in annotations:
                                break
                            if pd.isna(row["Stanowisko senatu"]):
                                break
                            if fileExists(dest_path + TRUE_CASE_STRING + "/" + row["Nr druku"].replace("/", "_") + ".pdf") or fileExists(dest_path + TRUE_CASE_STRING + "/" + row["Nr druku"].replace("/", "_") + ".docx") or fileExists(dest_path + FALSE_CASE_STRING + "/" + row["Nr druku"].replace("/", "_") + ".pdf") or fileExists(dest_path + FALSE_CASE_STRING + "/" + row["Nr druku"].replace("/", "_") + ".docx"):
                                break
                            time.sleep(2)
                            mapped_answer = mapAnswer(row["Stanowisko senatu"])
                            annotations[row["Nr druku"]] = mapped_answer

                            file_id = row["Nr druku"].split("/")[1]

                            if mapped_answer == FALSE_CASE_STRING:
                                downloadResult = downloadFile(row["Link do treści ustawy"], dest_path + FALSE_CASE_STRING + "/" + row["Nr druku"].replace("/", "_"), file_id)
                            if mapped_answer == TRUE_CASE_STRING:
                                downloadResult = downloadFile(row["Link do treści ustawy"], dest_path + TRUE_CASE_STRING + "/" + row["Nr druku"].replace("/", "_"), file_id)

                            if downloadResult:
                                break
                            else:
                                raise Exception("Failed to download the file")
                        except Exception as e:
                            print(e)
                            mullvad.changeVPN()
                            time.sleep(10)
                            annotations[row["Nr druku"]] = "NONE"
                            tries -= 1
                    with open(dest_path + "anns.json", 'w') as json_file:
                        json.dump(annotations, json_file)


except FileNotFoundError:
    print(f"File {file_path} not found.")
except Exception as e:
    print("An error occurred:", e)
