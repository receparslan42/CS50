import csv
import os
import yfinance as yf

# Directory of this file, where the csv files are stored
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():

    #Open Companies file
    with open(os.path.join(BASE_DIR, 'Companies.csv'), newline='') as csvfile:
        reader = csv.reader(csvfile, delimiter=' ', quotechar='|')


        for row in reader:
            try:
                if yf.Ticker(row[0]+".IS").info:
                    #Open Companies+ file for add companies which have bist
                    with open(os.path.join(BASE_DIR, 'Companies+.csv'), 'a',newline='') as csvfile2:
                        writer = csv.writer(csvfile2, delimiter=' ', quotechar='|', quoting=csv.QUOTE_MINIMAL)
                        writer.writerow([row[0]+".IS"])
            except:
                #Open Companies- file for add companies which have not bist
                with open(os.path.join(BASE_DIR, 'Companies-.csv'), 'a',newline='') as csvfile2:
                    writer = csv.writer(csvfile2, delimiter=' ', quotechar= '|', quoting=csv.QUOTE_MINIMAL)
                    writer.writerow([row[0]])



if __name__ == "__main__":
    main()