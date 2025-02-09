import pandas as pd
import os
import requests
import time

file_path = "../../senat/table_data.xlsx"
dest_path = "../../1_datasets/PPO/"
headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.102 Safari/537.36'}

def fileExists(file_path):
    return os.path.exists(file_path)

def createFolder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

def downloadFile(url, save_path):
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        with open(save_path, 'wb') as f:
            f.write(response.content)
        print(f"File downloaded successfully at: {save_path}")
        return True
    else:
        print(f"Failed to download file from {url}")
        return False

try:
    with pd.ExcelFile(file_path) as xls:
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name)
            print(f"Sheet Name: {sheet_name}")
            if df.empty:
                print("The sheet is empty.")
            else:
                selected_columns = ["Nr druku", "Ustawa", "Link do ustawy", "Link decyzji senatu",
                                    "Link do procesu senatu"]
                path = dest_path + sheet_name
                createFolder(path)
                createFolder(path + "/input")
                createFolder(path + "/result")
                for index, row in df.iterrows():
                    tries = 3
                    while True and tries != 0:
                        try:
                            if pd.isna(row["Link decyzji senatu"]):
                                break
                            input_file_path = path + "/input/" + str(row["Nr druku"]) + ".pdf"
                            input_result = False
                            if not fileExists(input_file_path):
                                input_result = downloadFile(row["Link do ustawy"],input_file_path)
                            else:
                                input_result = True
                                print(f"File {input_file_path} already found!")

                            result_file_path = path + "/result/" + str(row["Nr druku"]) + ".pdf"
                            result_result = False
                            if not fileExists(result_file_path):
                                result_result = downloadFile(row["Link decyzji senatu"], result_file_path)
                            else:
                                result_result = True
                                print(f"File {result_file_path} already found!")

                            if result_result and input_result:
                                break
                            else:
                                tries -= 1
                        except Exception as e:
                            print(e)
                            time.sleep(20)
                            tries -= 1


except FileNotFoundError:
    print(f"File {file_path} not found.")
except Exception as e:
    print("An error occurred:", e)
