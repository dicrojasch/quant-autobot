import os
import sys
import pytest

# Add project root to sys.path so 'src' can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.utils import load_config
from src.connection import IBConnection

def test_integration_ib_connection():
    """
    Verifica que podemos conectarnos a IB Gateway/TWS (Fase 1).
    Requiere que TWS/Gateway esté abierto.
    """
    # Load config and override clientId for tests
    config = load_config()
    conn = IBConnection(
        host=config['connection']['host'], 
        port=config['connection']['port'], 
        client_id=99
    )
    connected = conn.connect()
    
    if not connected:
        pytest.skip(f"No se pudo conectar a {config['connection']['host']}:{config['connection']['port']}. ¿Está corriendo TWS/Gateway?")
        
    assert conn.ib.isConnected()
    conn.disconnect()
    assert not conn.ib.isConnected()
