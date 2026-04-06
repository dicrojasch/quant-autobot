# Quant Autobot 🚀

An automated trading bot for Interactive Brokers (IBKR) built with `ib_insync`. This project provides a modular structure for strategy development, risk management, and order execution.

## 📁 Project Structure

```text
├── data/               # Local cache for historical data (CSV/Parquet)
├── logs/               # Application execution and error logs
├── notebooks/          # EDA and model prototyping (Jupyter)
├── src/                # Core source code
│   ├── main.py         # Entry point for the bot
│   ├── connection.py   # IBKR Gateway/TWS connection logic
│   ├── strategy.py     # Trading logic and signal generation
│   ├── execution.py    # Order management (OMS)
│   └── utils.py        # Helper functions (Config loading, Logging)
├── tests/              # Test suite
│   ├── unit/            # Logic tests (no connectivity required)
│   └── integration/     # Connectivity tests (requires TWS/Gateway)
├── config.yaml         # Strategy parameters (stop-loss, symbols, etc.)
├── requirements.txt    # Project dependencies
└── AGENTS.md           # Developer and contributor guidelines
```

## 🛠 Getting Started

### 1. Prerequisites
- **Python 3.10+**
- **Interactive Brokers Account** (Paper Trading recommended)
- **IB Gateway or TWS** installed and running.
- **Enable API Access:** In TWS/Gateway, go to `Settings > API > Precautions` and ensure "Read-Only API" is unchecked if you want to place orders.

### 2. Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd quant-autobot

# Set up virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Customize your strategy and connection details in `config.yaml`:
```yaml
connection:
  host: "127.0.0.1"
  port: 7497             # Default for Paper Trading
  clientId: 1

strategy:
  symbols: ["AAPL", "TSLA", "GOOGL"]
  stop_loss_pct: 0.02
  take_profit_pct: 0.05
```

### 4. Running the Bot
```bash
python src/main.py
```

## 🧪 Testing

We use `pytest` for validation. Ensure you are in the project root:

```bash
# Run all tests (skips integration if no connection is active)
pytest

# Run specific integration tests
pytest tests/integration/test_int_order_execution.py
```

## 📝 Developer Guidelines

For detailed information on code style, testing patterns, and project conventions, please see [AGENTS.md](AGENTS.md).

---
**Disclaimer:** *Trading involves significant risk. This software is provided "as is" and for educational purposes. Always use a Paper Trading account for testing before even considering live execution.*
