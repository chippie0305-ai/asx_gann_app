
from flask import Flask
import math
import pytz
from datetime import datetime
import yfinance as yf

app = Flask(__name__)

# Existing get_asx_gann_astrology function adapted to return a dictionary
def get_asx_gann_astrology(ticker="BHP.AX"):
    stock = yf.Ticker(ticker)
    # Check if stock.fast_info is available, otherwise fall back to .info
    price = None
    if hasattr(stock, 'fast_info') and stock.fast_info and 'last_price' in stock.fast_info:
        price = stock.fast_info['last_price']
    else:
        # Fallback for when fast_info is not available or incomplete
        info = stock.info
        if 'currentPrice' in info:
            price = info['currentPrice']
        elif 'regularMarketPrice' in info:
            price = info['regularMarketPrice']

    if price is None:
        return {"error": "Could not retrieve price for {}".format(ticker)}

    root = math.sqrt(price)
    v_90 = math.pow(root + 0.5, 2)
    v_180 = math.pow(root + 1.0, 2)
    v_360 = math.pow(root + 2.0, 2)

    sydney_tz = pytz.timezone('Australia/Sydney')
    now = datetime.now(sydney_tz)

    report_data = {
        "ticker": ticker,
        "current_price": price,
        "90_vibration": v_90,
        "180_vibration": v_180,
        "360_vibration": v_360,
        "sydney_market_time": now.strftime('%H:%M:%S')
    }
    return report_data

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/gann/<ticker_symbol>')
def gann_report(ticker_symbol):
    report = get_asx_gann_astrology(ticker_symbol.upper())
    # For now, return the string representation of the dictionary
    return str(report)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
