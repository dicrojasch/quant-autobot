import pytest
from ib_insync import Stock, MarketOrder
from src.connection import IBConnection

def test_int_order_execution():
    """
    Integración: Generar una orden inicial.
    Verifica que podemos conectarnos, buscar precio y emitir una orden simulada (Paper Trading).
    """
    # 1. Initialize connection
    # Using a unique clientId for testing (e.g., 10)
    conn = IBConnection(host='127.0.0.1', port=7497, client_id=10)
    
    if not conn.connect():
        pytest.skip("No se pudo conectar a IB Gateway. ¿Está corriendo en puerto 7497?")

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
