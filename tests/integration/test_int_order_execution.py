import os
import sys
import pytest

# Add project root to sys.path so 'src' can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from ib_insync import Stock, MarketOrder
from src.utils import load_config
from src.connection import IBConnection

def test_int_order_execution():
    """
    Integración: Generar una orden inicial.
    Verifica que podemos conectarnos, buscar precio y emitir una orden simulada (Paper Trading).
    """
    # 1. Initialize connection using config file settings
    config = load_config()
    
    # We use config settings but with a unique clientId (e.g., 10) to avoid conflicts
    conn = IBConnection(
        host=config['connection']['host'], 
        port=config['connection']['port'], 
        client_id=10
    )
    
    if not conn.connect():
        pytest.skip(f"No se pudo conectar a {config['connection']['host']}:{config['connection']['port']}. ¿Está corriendo IB Gateway/TWS?")

    try:
        ib = conn.ib
        
        # 2. Define a Contract (Equity)
        # We'll use a highly liquid stock for testing
        symbol = 'AAPL'
        contract = Stock(symbol, 'SMART', 'USD')
        
        print(f"Requesting market data for {symbol}...")
        ib.qualifyContracts(contract)
        
        # 3. Get a quick snapshot of the Price
        # This is a synchronous request for testing purposes
        tickers = ib.reqTickers(contract)
        if not tickers:
            pytest.skip(f"No se pudo obtener data de mercado para {symbol}")
            
        ticker = tickers[0]
        print(f"Current Market Price for {symbol}: Bid={ticker.bid}, Ask={ticker.ask}")

        # 4. Place a Market Order (1 Share)
        # IMPORTANT: This is Paper Trading, so no real money is used.
        print(f"Sending Market Order for 1 share of {symbol}...")
        order = MarketOrder('BUY', 1)
        trade = ib.placeOrder(contract, order)
        
        # 5. Wait for the order status to update
        # We wait a few seconds to see the 'Filled' status
        ib.sleep(3)
        print(f"Order Status: {trade.orderStatus.status}")
        
        if trade.orderStatus.status == 'Filled':
            print(f"Success! Average Fill Price: {trade.orderStatus.avgFillPrice}")
            
        # Assert that the order was at least submitted without errors
        assert trade.orderStatus.status in ['PreSubmitted', 'Submitted', 'Filled', 'Inactive']

    finally:
        # 6. Always disconnect gracefully
        print("Disconnecting...")
        conn.disconnect()

if __name__ == "__main__":
    # Permite correr este archivo como un script normal `python test_int_order_execution.py`
    test_int_order_execution()
