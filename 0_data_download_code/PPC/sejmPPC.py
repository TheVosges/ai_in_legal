import pandas as pd
import os
import requests
import time
import json
from bs4 import BeautifulSoup
import sejm.mullvad as mullvad

file_path = "../../sejmApi/przyjeteUstawyCategoires.xlsx"
dest_path = "../../1_datasets/PPC/"
headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.102 Safari/537.36'}

def fileExists(file_path):
    return os.path.exists(file_path)

def createFolder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

def downloadFile(url, save_path):
    file = requests.get(url, headers=headers)
    if file.status_code == 200:
        with open(save_path, 'wb') as f:
            f.write(file.content)
        print(f"File downloaded successfully at: {save_path}")
        return True
    print(f"Failed to download file from {url}")
    return False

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
                createFolder(dest_path + "data")
                for index, row in df.iterrows():
                    tries = 3
                    while True and tries != 0:
                        id_druku = row["ELI"].replace("/", "_")
                        url_druku = str(row["DownloadURL"])
                        print(f"{id_druku} : {url_druku}")
                        try:
                            if row["ELI"] in annotations:
                                break
                            if pd.isna(url_druku):
                                break
                            if fileExists(dest_path + "data/" + id_druku + ".pdf"):
                                break
                            annotations[id_druku] = row["Keywords"]

                            downloadResult = downloadFile(url_druku, dest_path + "data/" + id_druku + ".pdf")
                            if downloadResult:
                                break
                            else:
                                raise Exception("Failed to download the file")
                        except Exception as e:
                            time.sleep(10)
                            annotations[id_druku] = "NONE"
                            tries -= 1
                    with open(dest_path + "anns.json", 'w') as json_file:
                        json.dump(annotations, json_file)


except FileNotFoundError:
    print(f"File {file_path} not found.")
except Exception as e:
    print("An error occurred:", e)
