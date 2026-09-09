import requests

def get_target_currency():
    target = input("Convert USD to which currency? (INR/EUR/GBP/JPY, or 'q' to quit): ").upper()
    return target

def get_valid_amount():
    try:
        amount = float(input("Enter amount in USD: "))
        return amount
    except ValueError:
        return None

def convert(amount, currency_code, rates):
    return amount * rates[currency_code]

def get_live_rates():
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        return data["rates"]
    except requests.exceptions.RequestException:
        return None

rates = get_live_rates()

if rates is None:
    print("Couldn't fetch live rates. Check your internet connection.")
else:
    while True:
        target = get_target_currency()

        if target == "Q":
            break

        if target not in rates:
            print("Invalid currency code. Try again.")
            continue

        amount = get_valid_amount()
        if amount is None:
            print("That's not a valid number. Try again.")
            continue

        converted = convert(amount, target, rates)
        print(f"{amount} USD = {converted} {target}")
