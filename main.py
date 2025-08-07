rates = {
    "USD" : 1.0,
    "EUR" : 0.85,
    "PKR" : 277.5,
    "INR" : 83.2,
}
print("welcome to currency convertor")
print("available currency USD,INR,PKR,EUR")

amount = float (input("enter amount: "))
from_currency = input("from_currency (USD,EUR,INR,PKR): ").upper()
to_currency = input("to_curruncy (USD,INR,EUR,PKR): ")  .upper()

if from_currency in rates and to_currency in rates :
    usd_amount = amount / rates[from_currency]
    converted = usd_amount * rates [to_currency]
    print(f"{amount} {from_currency} = {round(converted,2)} {to_currency}")
else:
    print("invalid currency code")