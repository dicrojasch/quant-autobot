# Quant Autobot

An automated trading bot for Interactive Brokers (IBKR) using `ib_insync`.

## Project Structure

```
├── data/               # Local cache for historical data (CSV/Parquet)
├── logs/               # Execution and error logs
├── notebooks/          # EDA and model prototyping (Jupyter)
├── src/                # Core source code
│   ├── main.py         # Entry point for the bot
│   ├── connection.py   # IBKR Gateway connection logic
│   ├── strategy.py     # Trading logic and signal generation
│   ├── execution.py    # Order management (OMS)
│   └── utils.py        # Helper functions
├── tests/              # Unit tests for your signals
├── .gitignore          # To ignore .env and __pycache__
├── config.yaml         # Strategy parameters (stop-loss, symbols)
├── requirements.txt    # Dependencies (ib_insync, pandas, etc.)
└── README.md           # Project documentation
```

## Getting Started

1. Set up a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Ensure TWS or IB Gateway is running and API access is enabled.

4. Run the bot:
   ```bash
   python src/main.py
   ```
