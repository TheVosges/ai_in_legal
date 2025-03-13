import pandas as pd
from openpyxl import Workbook

file_path = "table_data10.xlsx"

try:
    wb = Workbook()
    ws = wb.active
    with pd.ExcelFile(file_path) as xls:
        row_index = 2
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name, header=1)
            print(f"Sheet Name: {sheet_name}")
            if df.empty:
                print("The sheet is empty.")
            else:
                selected_columns = ["Nr druku", "Tytuł", "Adres publikacyjnyy", "Link procesu legislacyjnego",
                                    "Link do adresu publikacji"]
                for index, row in df.iterrows():
                    if row_index == 2:
                        ws.cell(row=1, column=1, value=str(selected_columns[0]))
                        ws.cell(row=1, column=2, value=str(selected_columns[1]))
                        ws.cell(row=1, column=3, value=str(selected_columns[2]))
                        ws.cell(row=1, column=4, value=str(selected_columns[3]))
                        ws.cell(row=1, column=5, value=str(selected_columns[4]))
                    ws.cell(row=row_index, column=1, value=str(sheet_name) + "/"+ str(row[0]))
                    ws.cell(row=row_index, column=2, value=row[1])
                    ws.cell(row=row_index, column=3, value=row[2])
                    ws.cell(row=row_index, column=4, value=row[3])
                    ws.cell(row=row_index, column=5, value=row[4])
                    row_index+=1
        wb.save("merged10.xlsx")


except FileNotFoundError:
    print(f"File {file_path} not found.")
except Exception as e:
    print("An error occurred:", e)
