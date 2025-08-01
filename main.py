import pandas as pd

# STRATEGY SWITCH (uncomment only one)
#from src.strategy import apply_strategy
from src.strategy_straddle import apply_strategy

from src.simulator import simulate_trades
from src.plotter import plot_balance

# Load CSV data
df = pd.read_csv('data/nifty_data.csv')

# Apply strategy to each row
df['Signal'] = df.apply(apply_strategy, axis=1)

# Simulate trades based on signals
trades, final_balance = simulate_trades(df)

# Print trade log
print("\n--- Trade Log ---")
for t in trades:
    print(f"{t[0]} @ {t[1]} → {t[2]} | P&L: {t[3]}")

# Print summary
straddle_trades = sum(1 for t in trades if t[0] == "STRADDLE")
buy_trades = sum(1 for t in trades if t[0] == "BUY")
sell_trades = sum(1 for t in trades if t[0] == "SELL")

print(f"\nTotal Trades: {len(trades)}")
print(f"STRADDLE Trades: {straddle_trades}")
print(f"BUY Trades: {buy_trades}")
print(f"SELL Trades: {sell_trades}")
print(f"Winning Trades: {sum(1 for t in trades if t[3] > 0)}")
print(f"Losing Trades: {sum(1 for t in trades if t[3] < 0)}")
print(f"Net P&L: ₹{final_balance - 100000:.2f}")
 
# Debug how many STRADDLE signals were actually assigned
print("\nSignal Value Counts:\n")
print(df['Signal'].value_counts())

# Plot P&L performance
plot_balance(trades)
