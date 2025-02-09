import requests
from openpyxl import Workbook
import json
from tqdm import tqdm
import time

akty = [
    {"actsCount":92837,"code":"DU","name":"Dziennik Ustaw","shortName":"Dz.U.",
     "years":[1918,1919,1920,1921,1922,1923,1924,1925,1926,1927,1928,1929,1930,1931,1932,1933,1934,1935,1936,1937,1938,1939,1944,1945,1946,1947,1948,1949,1950,1951,1952,1953,1954,1955,1956,1957,1958,1959,1960,1961,1962,1963,1964,1965,1966,1967,1968,1969,1970,1971,1972,1973,1974,1975,1976,1977,1978,1979,1980,1981,1982,1983,1984,1985,1986,1987,1988,1989,1990,1991,1992,1993,1994,1995,1996,1997,1998,1999,2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024]},
    {"actsCount":63396,"code":"MP","name":"Monitor Polski","shortName":"M.P.",
     "years":[1930,1931,1932,1933,1934,1935,1936,1937,1938,1939,1945,1946,1947,1948,1949,1950,1951,1952,1953,1954,1955,1956,1957,1958,1959,1960,1961,1962,1963,1964,1965,1966,1967,1968,1969,1970,1971,1972,1973,1974,1975,1976,1977,1978,1979,1980,1981,1982,1983,1984,1985,1986,1987,1988,1989,1990,1991,1992,1993,1994,1995,1996,1997,1998,1999,2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024]}]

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
    years = [2024, 2023, 2022]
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

            wb.save("przyjeteUstawyCategoires.xlsx")
