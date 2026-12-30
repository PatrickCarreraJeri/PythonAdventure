
import yfinance as yf
# last changes made, 2026-12-29. 
def main():
    stock_price = get_stock_price()
    send_text_message(f"The current stock price is: ${stock_price}")
    get_stocks_in_region("se")  # Example usage of the function


def filter_stocks_in_region(stocks):
    # Filter stocks based on rules or criteria (e.g., price, volume, etc.)
    print(stocks)
    print(type(stocks))
    print("new function") 
    return 0
    
def get_stocks_in_region(region):
    get_valid_regions = yf.EquityQuery("eq", ["region", "se"])  # Fetch valid regions
    get_valid_regions = list(get_valid_regions.valid_values["region"])  # Extract valid regions

    if region not in get_valid_regions: 
        print(f"Invalid region: {region}.  \nValid regions are: {" ".join(get_valid_regions)}")
        return 0
    
    
    Query = yf.EquityQuery("eq", ["region", region])
    print(Query)
    response = yf.screen(Query, size=25)  # Fetch up to 250 per request
    for stock in response["quotes"]: 
        print(stock.get("shortName"))
        
    print(" ".join(response["quotes"][0].keys()))      

    return response

def get_stock_price():
    
    ticker = yf.Ticker("AAPL") # Works for Swedish stocks too, like "VOLV-B.ST" or "ERIC-B.ST"
    price = ticker.fast_info["last_price"]
    
    return price  # Dummy stock price

def send_text_message(message):
    # Placeholder for sending a text message
    print(f"Sending text message: {message}")

# 5. The entry point guard (the thing you remembered!)
if __name__ == "__main__":
    main()