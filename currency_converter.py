import requests
def get_rates():
    response = requests.get("https://api.frankfurter.dev/v1/latest", params={"base": "USD"}, timeout=10)
    response.raise_for_status() # raise an error if the request failed
    data = response.json()
    rates = data["rates"]
    rates["USD"] = 1.0  # the API leaves out the base currency, so add it back
    return rates



def main():
    print("Welcome to the currency converter!")
    try:
        RATES = get_rates()
    except requests.RequestException:
        print("Error fetching currency rates. Please check your internet connection and try again.")
        return
    while True:
        while True:
            text = input('please enter the amount you would like to convert (or type "exit" to quit): ').strip().lower()
            if text == "exit":
                print("Thank you for using the currency converter!")
                return

            try:
                amount = float(text)
                if amount < 0:
                    print("Invalid amount. Please enter a positive number.")
                    continue
                break
            except ValueError:
                print("Invalid number. Please try again.")

        from_currency = get_currency("please enter the currency you would like to convert from eg.(USD,AUD,EUR,GBP,JPY,CAD,INR):", RATES)
        to_currency = get_currency("please enter the currency you would like to convert to eg.(USD,AUD,EUR,GBP,JPY,CAD,INR):", RATES)

        result = convert(amount, from_currency, to_currency, RATES)
        print(f"{amount:,.2f} {from_currency} = {result:,.2f} {to_currency}")

def get_currency(prompt, RATES):
    while True:
        currency = input(prompt).strip().upper()
        if currency in RATES:
            return currency
        else:
            print(f"Invalid currency. Available currencies: {', '.join(sorted(RATES))}")

def convert(amount, from_curr, to_curr, RATES):
    amt_in_usd = amount / RATES[from_curr]
    return amt_in_usd * RATES[to_curr]

if __name__ == "__main__": 
    main()