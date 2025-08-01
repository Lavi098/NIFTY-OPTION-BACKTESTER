# src/plotter.py

import matplotlib.pyplot as plt

def plot_balance(trades, start_balance=100000):
    balances = [start_balance]
    for t in trades:
        balances.append(balances[-1] + t[3])  # t[3] is P&L

    plt.figure(figsize=(10, 5))
    plt.plot(balances, marker='o', linestyle='-', color='blue')
    plt.title("Capital Growth Over Time")
    plt.xlabel("Trade Number")
    plt.ylabel("Balance (₹)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/performance_chart.png")
    plt.show()
