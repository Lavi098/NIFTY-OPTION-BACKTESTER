# src/strategy.py

def apply_strategy(row):
    """
    Simple placeholder strategy:
    - Buy if price > VWAP and OI increased
    - Sell if price < VWAP and OI increased
    """
    price = row['LTP']
    vwap = row['VWAP']
    oi_change = row['OI Change']

    if price > vwap and oi_change > 0:
        return "BUY"
    elif price < vwap and oi_change > 0:
        return "SELL"
    else:
        return "HOLD"
