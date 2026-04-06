import os
import sys
import logging

# Ensure the project root is in the system path for absolute imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils import load_config, setup_logging
from src.connection import IBConnection
from src.strategy import TradingStrategy
from src.execution import OrderManagementSystem

def main():
    # 1. Setup Logging
    setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("Starting Quant Autobot...")

    # 2. Load Config
    config = load_config()
    
    # 3. Connection Setup
    conn = IBConnection(
        host=config['connection']['host'],
        port=config['connection']['port'],
        client_id=config['connection']['clientId']
    )
    
    if not conn.connect():
        logger.error("Could not establish connection to IBKR. Exiting.")
        return

    try:
        # 4. Strategy & OMS Setup
        strategy = TradingStrategy(
            symbols=config['strategy']['symbols'],
            stop_loss_pct=config['strategy']['stop_loss_pct'],
            take_profit_pct=config['strategy']['take_profit_pct']
        )
        oms = OrderManagementSystem(conn.ib)

        # 5. Bot Loop
        logger.info("Bot started successfully. Waiting for signals...")
        # To keep example script running indefinitely
        # ib.run() or while loop using events
        
    except KeyboardInterrupt:
        logger.info("Bot interrupted by USER.")
    finally:
        conn.disconnect()

if __name__ == "__main__":
    main()
