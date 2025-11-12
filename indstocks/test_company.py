from bharatstocks import Quote
import json

def show_company_summary(symbol: str):
    print(f"🔹 Fetching data for: {symbol}\n")

    quote = Quote(symbol)
    print("Current Price:", quote.get_current_price())

    print("\nCompany Info:")
    info = quote.get_stock_info()
    for k, v in info.items():
        print(f"  {k}: {v}")

    print("\nRecent Historical Data (last 5 days):")
    try:
        hist_raw = quote.get_stock_historical_data()
        data = json.loads(hist_raw)
        for entry in data["data"][:5]:
            print(
                f"  {entry['rowDate']} | "
                f"Open: {entry['last_open']} | "
                f"Close: {entry['last_close']} | "
                f"High: {entry['last_max']} | "
                f"Low: {entry['last_min']}"
            )
    except Exception as e:
        print(f"⚠️  Could not fetch historical data: {e}")

if __name__ == "__main__":
    show_company_summary("RELIANCE")  # change to RELIANCE or SBIN if needed