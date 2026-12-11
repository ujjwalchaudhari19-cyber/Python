# CS50P: Introduction to Programming with Python

My solutions and practice code for [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/), worked through as self-study. Everything here is written to learn the language, not for a certificate.

## What's in this repo

| Folder | Contents |
|---|---|
| `Basics/` | Lecture follow-along code, numbered `01-`, `02-`, ... in the order I wrote it |
| `WEEK-04/` | Libraries: `emojize`, `figlet`, `professor`, `bitcoin` |
| `WEEK-05/` | Unit tests: `twttr`, `plates`, `fuel`, with `pytest` |
| `WEEK-06/` | File I/O: `lines`, `pizza`, `scourgify` |


## Topics covered

| Lecture | Topic | Problems worked |
|---|---|---|
| 0 | Functions and variables | playback, faces, tip calculator |
| 1 | Conditionals | bank, file extensions |
| 2 | Loops | camelCase, coke machine, twttr, vanity plates |
| 3 | Exceptions | fuel gauge, taqueria, grocery list |
| 4 | Libraries | emojize, figlet, professor, bitcoin |
| 5 | Unit tests | test_twttr, test_plates, test_fuel |
| 6 | File I/O | lines of code, pizza, scourgify |
| 7 | Regular expressions | IPv4 validation, response validation |
| 8 | Object-oriented programming | cookie jar |

## Setup

Python 3.10 or newer. I use WSL (Ubuntu) with a virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
pip install pytest requests python-dotenv tabulate pyfiglet emoji
```

## Running a program

```bash
python3 WEEK-04/bitcoin.py 1
python3 WEEK-06/scourgify.py before.csv after.csv
```

## Running the tests

From inside the folder that holds the test file:

```bash
pytest
```

Note: some files in `Basics/` start with a number (`02-Calculator.py`), which isn't a valid module name, so `import` can't load them directly. Their tests load them with `importlib.util.spec_from_file_location` instead.

## API key for `bitcoin.py`

`bitcoin.py` calls the [CoinCap API](https://coincap.io/) and reads the key from an environment variable. It is never stored in the code.

1. Get a key from the CoinCap dashboard.
2. Create a file named `.env` next to the script:

   ```
   COINCAP_KEY=your_key_here
   ```

3. `.env` is listed in `.gitignore`, so it won't be committed.

## Notes

- `.gitignore` excludes `__pycache__/`, `.pytest_cache/`, virtual environments, `.env`, and `*.txt`.
- I used Claude for hints, debugging, and explanations while working through the problem sets.

## Acknowledgements

Problem sets are from [CS50P](https://cs50.harvard.edu/python/) by David J. Malan and Harvard's CS50 team. This repo is a learning log and isn't affiliated with Harvard or CS50.