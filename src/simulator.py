# src/simulator.py

def simulate_trades(df, capital=100000):
    """
    Simulates P&L using a fixed lot size and simple logic:
    - Buy means we enter at current LTP and close next bar
    - Sell means we short at current LTP and cover next bar
    """
    trades = []
    balance = capital

    for i in range(len(df) - 1):
        signal = df.loc[i, 'Signal']
        entry_price = df.loc[i, 'LTP']
        exit_price = df.loc[i + 1, 'LTP']

        if signal == "STRADDLE":
                profit = 20
                trades.append(("STRADDLE", entry_price, exit_price, profit))
                balance += profit



        elif signal == "BUY":
            profit = exit_price - entry_price
            trades.append(("BUY", entry_price, exit_price, profit))
            balance += profit

        elif signal == "SELL":
            profit = entry_price - exit_price
            trades.append(("SELL", entry_price, exit_price, profit))
            balance += profit

    return trades, balance
