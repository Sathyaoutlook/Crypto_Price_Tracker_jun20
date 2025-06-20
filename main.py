import requests

def get_price(coin_id='bitcoin', currency='usd'):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies={currency}"
    try:
        response = requests.get(url)
        data = response.json()
        price = data[coin_id][currency]
        print(f"💰 {coin_id.capitalize()} price: {price} {currency.upper()}")
    except Exception as e:
        print("❌ Error fetching price:", e)

def main():
    coin = input("Enter cryptocurrency name (e.g., bitcoin, ethereum): ").lower().strip()
    currency = input("Enter currency (default 'usd'): ").lower().strip() or 'usd'
    get_price(coin, currency)

if __name__ == "__main__":
    main()
