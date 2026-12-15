"""Currency converter: converts amounts between currencies using live exchange rates.

Rates come from the free Frankfurter API (https://frankfurter.dev).
Every conversion is saved to history.json so the record survives between runs.
"""

import json
from datetime import datetime

import requests

# File where past conversions are stored (ignored by Git via .gitignore)
HISTORY_FILE = "history.json"


def get_rates():
    """Fetch the latest exchange rates from the Frankfurter API.

    Returns a dict like {"AUD": 1.52, "EUR": 0.92, ...}, meaning 1 USD = X of each currency.
    Raises requests.RequestException if there's no internet, the server is too slow,
    or the server replies with an error.
    """
    response = requests.get(
        "https://api.frankfurter.dev/v1/latest",
        params={"base": "USD"},  # rates relative to 1 US dollar
        timeout=10,  # give up after 10 seconds instead of hanging forever
    )
    # requests doesn't treat error replies (404, 500...) as failures by default,
    # so turn them into an exception ourselves
    response.raise_for_status()

    data = response.json()  # turn the JSON text into a Python dict
    rates = data["rates"]  # we only need the inner dict of rates

    # The API leaves out the base currency itself, so add it back (1 USD = 1 USD)
    rates["USD"] = 1.0
    return rates


def load_history():
    """Return the list of past conversions from HISTORY_FILE.

    Returns an empty list on the first run (no file yet) or if the file is corrupted.
    """
    try:
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_history(history):
    """Write the full list of conversions to HISTORY_FILE as formatted JSON."""
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def make_record(amount, from_curr, to_curr, result):
    """Build one history entry (a dict) describing a single conversion."""
    return {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "amount": amount,
        "from": from_curr,
        "to": to_curr,
        "result": round(result, 2),
    }


def main():
    print("Welcome to the currency converter!")

    # Fetch the rates once at startup. If the API can't be reached,
    # show a friendly message and exit instead of crashing with a traceback.
    try:
        rates = get_rates()
    except requests.RequestException:
        print("Error fetching currency rates. Please check your internet connection and try again.")
        return

    history = load_history()

    # Outer loop: one pass = one full conversion. Only "exit" ends it (via return).
    while True:
        # Inner loop: keep asking until we get a valid, non-negative amount
        while True:
            text = input('please enter the amount you would like to convert (or type "exit" to quit): ').strip().lower()

            # Check for "exit" before converting to a number, so it can't cause a ValueError
            if text == "exit":
                print("Thank you for using the currency converter!")
                return  # ends main(), and with it both loops

            try:
                amount = float(text)
                if amount < 0:
                    print("Invalid amount. Please enter a positive number.")
                    continue  # ask again
                break  # valid amount: leave the inner loop and carry on
            except ValueError:
                print("Invalid number. Please try again.")

        # get_currency() keeps asking until the user enters a supported code
        from_currency = get_currency("please enter the currency you would like to convert from eg.(USD,AUD,EUR,GBP,JPY,CAD,INR): ", rates)
        to_currency = get_currency("please enter the currency you would like to convert to eg.(USD,AUD,EUR,GBP,JPY,CAD,INR): ", rates)

        result = convert(amount, from_currency, to_currency, rates)
        # :,.2f adds thousands separators and shows 2 decimal places
        print(f"{amount:,.2f} {from_currency} = {result:,.2f} {to_currency}")

        # Record this conversion and save straight away, so nothing is lost
        # even if the user closes the window instead of typing "exit"
        record = make_record(amount, from_currency, to_currency, result)
        history.append(record)
        save_history(history)


def get_currency(prompt, rates):
    """Ask for a currency code until the user enters one that exists in rates.

    Accepts any capitalisation and surrounding spaces (" aud " becomes "AUD").
    """
    while True:
        currency = input(prompt).strip().upper()
        if currency in rates:
            return currency
        print(f"Invalid currency. Available currencies: {', '.join(sorted(rates))}")


def convert(amount, from_curr, to_curr, rates):
    """Convert amount from from_curr to to_curr using the given rates.

    All rates are relative to USD, so convert to USD first, then to the target.
    Example: 154 AUD -> 154 / 1.54 = 100 USD -> 100 * 0.92 = 92 EUR
    """
    amt_in_usd = amount / rates[from_curr]
    return amt_in_usd * rates[to_curr]


# Only run main() when this file is run directly (python currency_converter.py),
# not when another file imports it, such as the tests
if __name__ == "__main__":
    main()