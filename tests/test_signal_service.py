import pytest
from unittest.mock import MagicMock
from app.services.signal_service import SignalService


class DummyRequest:
    def __init__(self):
        self.strategy_id = "st001"
        self.ce_price = 100
        self.pe_price = 80


def test_start_strategy(mocker):
    mock_registry = MagicMock()
    mock_registry.get.return_value = None

    mock_position_service = MagicMock()

    service = SignalService(mock_registry, mock_position_service)

    mock_db = MagicMock()
    request = DummyRequest()

    # Mock engine so thread doesn't actually run
    mock_engine = MagicMock()
    mocker.patch("app.services.signal_service.StrategyEngine", return_value=mock_engine)

    service.start("delta-neutral", request, mock_db)

    mock_engine.start.assert_called_once()