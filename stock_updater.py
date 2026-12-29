
import yfinance as yf

def main():
    stock_price = get_stock_price()
    send_text_message(f"The current stock price is: ${stock_price}")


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