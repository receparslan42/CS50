import sqlite3
import csv
import os
import yfinance as yf

# Directory of this file, where Tickers.db is stored
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    con = sqlite3.connect(os.path.join(BASE_DIR, "Tickers.db"))
    db = con.cursor()

    with open(os.path.join(BASE_DIR, "..", "Finance_csv", "Companies+.csv"),newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=" ", quotechar="|")
        for row in reader:
            try:
                db.execute("INSERT INTO tickers(symbol, name) VALUES (?, ?)",[row[0], yf.Ticker(row[0]).info["longName"]])
            except:
                db.execute("INSERT INTO tickers(symbol, name) VALUES (?, ?)",[row[0], input(row[0])])
            con.commit()


if __name__=="__main__":
    main()