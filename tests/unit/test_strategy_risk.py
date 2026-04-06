import pytest
from src.strategy import TradingStrategy

def test_strategy_initialization():
    """
    Pruebas de límites de capital y riesgo inicial config
    """
    strategy = TradingStrategy(
        symbols=["AAPL", "TSLA"],
        stop_loss_pct=0.02,
        take_profit_pct=0.05
    )
    assert strategy.symbols == ["AAPL", "TSLA"]
    assert strategy.stop_loss_pct == 0.02
    assert strategy.take_profit_pct == 0.05

def test_signal_generation_empty_data():
    strategy = TradingStrategy(["AAPL"], 0.02, 0.05)
    signal = strategy.generate_signal("AAPL", [])
    assert signal is None
