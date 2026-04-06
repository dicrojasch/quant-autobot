from ib_insync import IB
import logging

logger = logging.getLogger(__name__)


class IBConnection:
    def __init__(self, host="127.0.0.1", port=4002, client_id=1):
        self.ib = IB()
        self.host = host
        self.port = port
        self.client_id = client_id

    def connect(self):
        try:
            logger.info(f"Connecting to IBKR at {self.host}:{self.port}...")
            self.ib.connect(self.host, self.port, clientId=self.client_id)
            logger.info("Connected successfully.")
            return True
        except Exception as e:
            logger.error(f"Failed to connect: {e}")
            return False

    def disconnect(self):
        self.ib.disconnect()
        logger.info("Disconnected from IBKR.")
