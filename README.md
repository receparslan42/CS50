# CS50

My solutions to the problem sets of Harvard's [CS50](https://cs50.harvard.edu/) (2018 edition).

## Contents

| Folder | Language | What it contains |
|---|---|---|
| `pset1` | C | `Hello`, `Mario` and `Mario_Advanced` (pyramids of `#`), `Cash` (fewest coins for change), `Credit` (card number validation: AMEX, MASTERCARD, VISA) |
| `pset2` | C | `Caesar` and `Vigenere` ciphers |
| `pset3` | C | `recover` (recovers JPEGs from `card.raw`; `000.jpg`–`049.jpg` are its output), `resize/less` (`copy` and `resize` for BMP images) |
| `pset4` | C | `list` (array and linked-list exercises), `speller` (spell checker with dictionaries and expected outputs in `keys/`) |
| `pset5` | HTML, CSS | *Seven Wonders of the World*, a static website with one page per wonder |
| `pset6` | Python | Python versions of the pset1–pset2 programs, plus `Crack` (DES password cracker) and `Bleep` (censors banned words) |
| `pset7` | Python, Flask | `similarities` (compares two files by lines, sentences or substrings), `survey` (form that saves answers to `survey.csv` and shows them in a table) |
| `pset8` | Python, Flask, SQLite | `finance` (stock trading web app with live Borsa Istanbul prices), plus the helper scripts `Finance_csv` and `Finance_db` |

## Running

### C (pset1–pset4)

Most programs use the [CS50 library](https://github.com/cs50/libcs50), so install it first.

```bash
clang -o mario pset1/Mario.c -lcs50
./mario

clang -o caesar pset2/Caesar.c -lcs50
./caesar 13

clang -o recover pset3/recover/recover.c
./recover pset3/recover/card.raw

clang -o resize pset3/resize/less/resize.c
./resize 2 small.bmp large.bmp       # run inside pset3/resize/less

cd pset4/speller && make speller
./speller dictionaries/large keys/austen.txt
```

### Website (pset5)

Open `pset5/Seven Wonders of the World/index.html` in a browser.

### Python (pset6)

```bash
pip install cs50                     # needed by Bleep
python pset6/Mario.py
python pset6/Caesar.py 13
python pset6/Vigenere.py key
python pset6/Bleep/Bleep.py pset6/Bleep/banned.txt
python pset6/Crack.py <hash>         # needs Python 3.12 or older (uses the crypt module)
```

### Flask apps (pset7)

```bash
cd pset7/similarities
pip install -r requirements.txt
flask --app application run
python compare --lines inputs/hello.c inputs/hey.c   # command-line version

cd pset7/survey
pip install -r requirements.txt
flask --app application run
```

### Finance (pset8)

```bash
cd pset8/finance
pip install -r requirements.txt
flask run
```

`app.py` and `update.py` open the databases at the absolute path
`/home/recep/CS50/pset8/finance/`. Change these paths to match your machine before running.
`Finance.db` stores users and their transaction history. `Tickers.db` holds the list of
Borsa Istanbul tickers, whose prices `update.py` keeps refreshing from Yahoo Finance in the background.

The helper scripts were used to build `Tickers.db`. Their file paths are hardcoded too:

- `pset8/Finance_csv/app.py` checks every company in `Companies.csv` on Yahoo Finance and writes
  those listed on Borsa Istanbul to `Companies+.csv` and the others to `Companies-.csv`.
- `pset8/Finance_db/app.py` fills the `tickers` table with the symbols in `Companies+.csv` and their company names.
