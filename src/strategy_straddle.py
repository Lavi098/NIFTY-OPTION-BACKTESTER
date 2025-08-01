# src/strategy_straddle.py


def apply_strategy(row):
    
    """
    Basic straddle logic:
    - If price is close to VWAP (sideways market)
    - And OI increased => enter STRADDLE
    - Exit 1 candle later (handled in simulator)
    """
    price = row['LTP']
    vwap = row['VWAP']
    oi_change = row['OI Change']

    if abs(price - vwap) < 15 and oi_change > 2000:
        print(f"✅ STRADDLE triggered at LTP={price}, VWAP={vwap}, OI={oi_change}")
        return "STRADDLE"
        #return "STRADDLE"
    else:
        return "HOLD"
