import pytest
from src.connection import IBConnection

def test_integration_ib_connection():
    """
    Verifica que podemos conectarnos a IB Gateway/TWS (Fase 1).
    Requiere que TWS/Gateway esté abierto.
    """
    conn = IBConnection(host='127.0.0.1', port=7497, client_id=99)
    connected = conn.connect()
    
    if not connected:
        pytest.skip("No se pudo conectar a IBKR. ¿Está corriendo TWS/Gateway?")
        
    assert conn.ib.isConnected()
    conn.disconnect()
    assert not conn.ib.isConnected()
