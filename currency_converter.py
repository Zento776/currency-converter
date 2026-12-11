RATES = {
    "USD": 1.00,
    "AUD": 1.54,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 153.50,
    "CAD": 1.39,
    "INR": 84.40,
}

def main():
    print("Welcome to the currency converter!")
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

        from_currency = get_currency("please enter the currency you would like to convert from eg.(USD,AUD,EUR,GBP,JPY,CAD,INR):")
        to_currency = get_currency("please enter the currency you would like to convert to eg.(USD,AUD,EUR,GBP,JPY,CAD,INR):")

        result = convert(amount, from_currency, to_currency)
        print(f"{amount:,.2f} {from_currency} = {result:,.2f} {to_currency}")

def get_currency(prompt):
    while True:
        currency = input(prompt).strip().upper()
        if currency in RATES:
            return currency
        else:
            print("Invalid currency. Please try again. here are the available currencies: USD, AUD, EUR, GBP, JPY, CAD, INR.")

def convert(amount, from_curr, to_curr):
    amt_in_usd = amount / RATES[from_curr]
    return amt_in_usd * RATES[to_curr]

if __name__ == "__main__":
    main()