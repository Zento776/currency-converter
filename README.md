Here's a README you can paste in. Create `README.md` in your project folder (or replace the existing one) and paste everything inside the outer box:

````markdown
# Currency Converter

A command-line currency converter in Python that uses live exchange rates, validates every input, handles network failures gracefully, and keeps a history of past conversions.

## Features

- **Live exchange rates** for around 30 currencies from the free [Frankfurter API](https://frankfurter.dev)
- **Input validation**: rejects invalid amounts and unknown currency codes, and accepts any capitalisation (`aud`, ` AUD `)
- **Graceful error handling**: a clear message instead of a crash when there's no internet or the API is down
- **Conversion history**: every conversion is saved to `history.json` and kept between runs
- **Tested**: unit tests for the conversion logic with pytest

## Example

```
Welcome to the currency converter!
please enter the amount you would like to convert (or type "exit" to quit): 100
please enter the currency you would like to convert from eg.(USD,AUD,EUR,GBP,JPY,CAD,INR): usd
please enter the currency you would like to convert to eg.(USD,AUD,EUR,GBP,JPY,CAD,INR): aud
100.00 USD = 151.87 AUD
```

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Zento776/currency-converter.git
cd currency-converter

python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows (PowerShell)
source .venv/bin/activate       # macOS / Linux

pip install -r requirements.txt
python currency_converter.py
```

## Running the tests

```bash
pytest
```

The tests use fixed, made-up rates, so they run offline and always give the same result.

## How it works

1. `get_rates()` fetches the latest rates (1 USD = X) from the Frankfurter API once at startup.
2. The user enters an amount and two currency codes, each checked against the available rates.
3. `convert()` converts the amount to USD and then to the target currency.
4. Each conversion is appended to `history.json`.

## Project structure

```
currency_converter.py        # the program
test_currency_converter.py   # pytest tests for convert()
requirements.txt             # dependencies
```

## Roadmap

- [x] **v0**: command-line converter with hard-coded rates
- [x] **v1**: live rates, error handling, history file, tests
- [ ] **v2**: web interface with Streamlit
- [ ] **v3**: import an Excel sheet of foreign-currency prices and convert each row at its date's rate

## Data source

Exchange rates provided by [Frankfurter](https://frankfurter.dev), an open-source API for reference rates published by the European Central Bank and other sources.
````

The example output uses the AUD rate you saw in the interpreter, so it's realistic. Edit anything that doesn't sound like you. It's your project page.

Then commit and push:

```
git add README.md
git commit -m "Add README for v1"
git push
```

Open the repo on GitHub (on the `v1-live-rates` branch) to see how it renders. Then it's the pull request, the merge and the tag.