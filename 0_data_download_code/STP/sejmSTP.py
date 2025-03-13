import pandas as pd
import os
import requests
import time
import json
from bs4 import BeautifulSoup
import mullvad as mullvad

file_path = "../sejm/analizy10.xlsx"
dest_path = "../../1_datasets/STP/"
headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.102 Safari/537.36',
       'Cookie': "f5_cspm=1234; SessionID=B63FB178EE50B3C176270959893323F6F33CCB14; visid_incap_3054990=F8GLHGYWQku9ag9Ma6lIHg+N02UAAAAAQUIPAAAAAABG/nvZ51oBzKgXBYoRFYhY; nlbi_3054990=h4vzSeCA2Xzm8hdbQudUdQAAAADa93FHC3PSp5XhoylkR80j; incap_ses_323_3054990=/2blK4fnNH+wLlfqAYh7BG311GUAAAAAQ3paAAfWDmYvOWAEur757A==; incap_ses_687_3054990=S4f6aUrF4zNNZ4CMpLiICWFb2mUAAAAA7wA11pHT32uvALrhx/HcyQ==; incap_ses_325_3054990=rxV0D0wWETvtFZoZlKKCBJL72mUAAAAAsEBqtRpGKRF6RFz6nG7F1w==; incap_ses_519_3054990=DbmpZk3+XTLg6fG1A90zBz782mUAAAAAJEUurHoUu1SgoaNEDGASgg==; incap_ses_520_3054990=uuL1P5KvnEKnpcMP1mk3B0b82mUAAAAAYnwkcNA/zDd3oojcOG/wrA==; incap_ses_688_3054990=bN6CTbE+uWhu5YfJtUWMCSsA3WUAAAAAjzrPoZ8rK8sY7iI5/26AVg==; TS00000000076=08a02c1a15ab2800104682a4df3848f1848c85b57140812e51f161b2077dc23216309fdefc0154f6c44f248fa01517b80843d46c4809d0002090e7ad604cc37d90000103bd71ee7f4f0d1a27568b4b9ffab8a6b699ad0d5b224bd35440b84d6026d96fde82ce21279564c19a80beb76be685f00085eb2f932b6df5435719521b92f92bd6f9b3b5cbc2aaa6e10be0617bb6bf4963c01b45f04753111e818557c82cea3dc1105ee6d99923ea0c49fce61f46cf3c54166e34ffaad72bc7e0a564b11ac95416f0e92c4a0aff945c7ec44cf8d4885e4b63117580cdda516e7061a5ed20556e2426f99c2caf54083280b6ef7b5c2b817e6b0569f683a9c75b5887ad69cb3123f84eb029f7; TSPD_101_DID=08a02c1a15ab2800104682a4df3848f1848c85b57140812e51f161b2077dc23216309fdefc0154f6c44f248fa01517b80843d46c48063800b23871611e20b0ea7e8759d3fa5cfee93db090ea543c2a440216d4c06e70bcbb74ce9a96476a5d920805545f2549b585f7505dff77a0e5a0; TSPD_101=08a02c1a15ab28001183d50f925a3c8183c80969d1f7cf7ec20630bfab40e6e146e8025512ffed363f0d411750163cb608e35c449d051800d082d83d8c246ea9a4047d15281ac6650dbea271b6924581; TS0157497f=01ef84482e66bc1750e6495abc18d53f988035a85c992c8164c8d282ab39ba25f25298e66283ed032a1c4e3da951775dd45edb7d0eb013aa733ac460327169f03d68bb36998e6a07c0e74bdf5a785d45f0e869175cf061a1e5c90f5750ec5564a37c76ab6259da6537d009a565dc30d6703c0211fdea5b0e8d6ed49aad1ea5b46e63499b58; TSa8269e27073=08a02c1a15ab2800e0a041bd0858c8f67505c59824ddc0eff29af4670c68f382beff8384cd539920d7fb767cbb3d516d08211f1605021800596f3db752a5730a2c1f90840caeae9ea9090805adb18020:08211f16050c1800d7e666f72c575fa253ed7c0ea0cdceee589d5343cfdbb576; TSa8269e27029=08a02c1a15ab2800bc5796d1745c0e8e2b6bb65d966cf6cbf8e5abe3cd13ad182a7ba33b515ecdf8c0e60489b4c104b1; f5avr1014970157aaaaaaaaaaaaaaaa_cspm_=GFBHFHCCFLPNEOOGJILLAHGMHKGEOHEIEFGDGKDEEFOBGECLMFOAIFNMDIDCMGHFNDNCLDABCLEPKNGIACPAJGAEAHCDAGMOAENGCEKEIBGOFINEIEJHMDPNGHACNHDK; TSb86c9039027=08a02c1a15ab2000a24d870e30d14f46371e84a6533f107a82cc27b1d821306b7e2a6772deefc587083c332ce01130004baaecba43c4df330027a51c2529106a2bb2178a65b93e6937470335b1fb6b68b20493ba448bb302f42f9cee70ddb829; TSa8269e27077=08a02c1a15ab28005ce824a32c3d7386b98a1529323845fb3eb99e005506aaeb1f786b5eec6844e725dee25cec545c790839bb0b6517200056b3669ff69dc07128278c2ea0000262a1533cd3bedd31d3ac39b7329c11fd5d"}

def file_exists(directory, filename):
    # Get the file name without extension
    file_name_without_extension = os.path.splitext(filename)[0]

    # List all files in the directory
    files_in_directory = os.listdir(directory)

    # Check if any file matches the filename without extension
    for file in files_in_directory:
        if os.path.splitext(file)[0] == file_name_without_extension:
            return True

    return False

def createFolder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

def downloadBAS(url, save_path):
    file = requests.get(url, headers=headers)
    if file.status_code == 200:
        with open(save_path, 'wb') as f:
            f.write(file.content)
        print(f"File downloaded successfully at: {save_path}")
        return True
    print(f"Failed to download file from {url}")
    return False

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
    else:
        print(f"Failed to download file from {url}")
        return False

def getBASUrl(url):
    response = requests.get(url, headers=headers)
    submit_button = None
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        submit_button = soup.find('button', text="submit")
        if submit_button:
            return "ROBOT_ERROR"
        table = soup.find('table')
        if table:
            first_link = table.find('a', href=True)
            return first_link['href'] if first_link else None
        else:
            return "ROBOT_ERROR"


def split_in_half(string):
  mid = len(string) // 2
  return string[:mid]

BAS = "BAS"
INPUT = "input"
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
                createFolder(dest_path + BAS)
                createFolder(dest_path + INPUT)
                for index, row in df[::-1].iterrows():
                    tries = 3
                    while True and tries != 0:
                        year = str(row["Nr druku"]).split("/")[0]
                        # print(year)
                        if (year!="10"):
                            break
                        id_druku = str(row["Nr druku"]).split("/")[1]
                        if id_druku.find("-") != -1:
                            id_druku = split_in_half(id_druku.split("-")[0])
                        url_druku = row["Link do treści ustawy"]
                        url_BAS = row["Link do analiz sejmowych"]
                        file_name = year + "_" + id_druku
                        try:
                            if file_name in annotations:
                                if annotations[file_name] == "YES" or annotations[file_name] == "NONE":
                                    break
                            #Check if BAS exists
                            downloadBASResult = file_exists(dest_path + BAS, year + "_" + id_druku)
                            downloadResult = file_exists(dest_path + INPUT, year + "_" + id_druku)
                            print(f"{file_name} : {downloadBASResult} : {downloadResult} : {url_druku}")
                            if downloadResult is True and downloadBASResult is True:
                                break
                            # if downloadResult is False and downloadBASResult is False:
                            #     break
                            print(f"{file_name} : {downloadBASResult} : {downloadResult} : {url_druku}")
                            if not downloadBASResult:
                                urlBASResult = getBASUrl(url_BAS)
                                if urlBASResult == "ROBOT_ERROR":
                                    raise Exception("Changing VPN...")
                                if urlBASResult is None:
                                    print("No BAS data...")
                                    annotations[year + "_" + id_druku] = "NONE"
                                    break
                                print("Downloading BAS...")
                                # Download BAS
                                extension = urlBASResult.split(".")[-1]
                                BASsavePath = dest_path + BAS + "/" + year + "_" + id_druku + "." + extension
                                if not downloadBASResult:
                                    downloadBASResult = downloadBAS(urlBASResult, BASsavePath)

                            if not downloadResult:
                                url1 = row["Link do treści ustawy"]
                                print(f"Downloading act... {url1}")
                                if row["Link do treści ustawy"].find("-A") != -1:
                                    url1 = row["Link do treści ustawy"].split("=")[0] + "=" + id_druku
                                downloadResult = downloadFile(url1, dest_path + INPUT + "/" + year + "_" + id_druku, id_druku)
                            if downloadResult and downloadBASResult:
                                annotations[row["Nr druku"]] = "YES"
                                break
                            else:
                                raise Exception("Failed to download the files")

                        except Exception as e:
                            print(e)
                            mullvad.changeVPN()
                            time.sleep(5)
                            annotations[file_name] = "NO"
                            tries -= 1
                    with open(dest_path + "anns.json", 'w') as json_file:
                        json.dump(annotations, json_file)


except FileNotFoundError:
    print(f"File {file_path} not found.")
except Exception as e:
    print("An error occurred:", e)
