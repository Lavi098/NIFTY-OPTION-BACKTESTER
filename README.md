# 📈 NIFTY Straddle Trading Simulator

A simple backtesting engine for simulating real-world **straddle strategies** on NIFTY intraday data. It helps retail traders practice and test logic without risking money.

---

## 📊 Project Features

- Signal logic for **STRADDLE**, **BUY**, and **SELL**
- Supports custom CSVs with LTP, VWAP, and OI
- Simulates trades and P&L with visual balance tracking
- Easily switch between strategies with modular code

---

## 🧠 Strategies Included

- `strategy.py`: Basic directional strategy (BUY/SELL)
- `strategy_straddle.py`: Straddle strategy based on VWAP and OI conditions

> ⚠️ Use only one strategy at a time in `main.py`.

---

## 🛠️ Technologies Used

- **Frontend (Chart)**: Matplotlib
- **Backend / Simulation**: Python (pandas, file-based logic)
- **Structure**: Modular Python scripts

---

## 📁 Folder Structure

src/
├── strategy.py
├── strategy_straddle.py
├── simulator.py
└── plotter.py
data/
└── nifty_data.csv
results/
└── performance_chart.png
main.py
README.md
requirements.txt





---

## ▶️ How to Run

```bash
# Step 1: Clone the repo

# Step 2: Install dependencies
pip install -r requirements.txt

# Step 3: Run the backtest
python main.py
