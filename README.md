# Currency Converter

A Python currency converter with live exchange rates, available as a web app and a command-line tool. It validates every input, handles network failures gracefully, and keeps a shared history of past conversions.

![Currency converter web app]

## Features

- **Web app** built with Streamlit: an amount box, currency dropdowns, and a conversion history table
- **Command-line version** for quick conversions in the terminal
- **Live exchange rates** for around 30 currencies from the free [Frankfurter API](https://frankfurter.dev)
- **Input validation**: no negative amounts and no unknown currency codes
- **Graceful error handling**: a clear message instead of a crash when there's no internet or the API is down
- **Shared conversion history**: both versions save to the same `history.json`, kept between runs
- **Tested**: unit tests for the conversion logic with pytest

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Zento776/currency-converter.git
cd currency-converter

python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows (PowerShell)
source .venv/bin/activate       # macOS / Linux

pip install -r requirements.txt
```

### Web app

```bash
streamlit run app.py
```

This opens the app in your browser.

### Command line

```bash
python currency_converter.py
```

```
Welcome to the currency converter!
please enter the amount you would like to convert (or type "exit" to quit): 100
please enter the currency you would like to convert from eg.(USD,AUD,EUR,GBP,JPY,CAD,INR): usd
please enter the currency you would like to convert to eg.(USD,AUD,EUR,GBP,JPY,CAD,INR): aud
100.00 USD = 151.87 AUD
```

## Running the tests

```bash
pytest
```

The tests use fixed, made-up rates, so they run offline and always give the same result.

## How it works

All the logic lives in `currency_converter.py`, and both interfaces reuse it:

1. `get_rates()` fetches the latest rates (1 USD = X) from the Frankfurter API. The web app caches them for an hour, so it doesn't call the API on every click.
2. `convert()` converts the amount to USD and then to the target currency.
3. `make_record()` describes each conversion, and `save_history()` appends it to `history.json`.

`app.py` only handles the web page, and `main()` in `currency_converter.py` only handles the terminal, so the conversion logic is written once and shared.

## Project structure

```
app.py                       # Streamlit web app
currency_converter.py        # conversion logic and the command-line version
test_currency_converter.py   # pytest tests for convert()
requirements.txt             # dependencies
screenshot.png               # screenshot used in this README
```

## Roadmap

- [x] **v0**: command-line converter with hard-coded rates
- [x] **v1**: live rates, error handling, history file, tests
- [x] **v2**: web interface with Streamlit
- [ ] **v3**: import an Excel sheet of foreign-currency prices and convert each row at its date's rate

## Data source

Exchange rates provided by [Frankfurter](https://frankfurter.dev), an open-source API for reference rates published by the European Central Bank and other sources.