import pytest
from unittest.mock import MagicMock
from app.services.strategy_service import StrategyService


def test_run_calls_signal_service(mocker):
    strategy_service = StrategyService()

    mock_signal_service = MagicMock()
    strategy_service.signal_service = mock_signal_service

    mock_db = MagicMock()

    class DummyRequest:
        strategy_id = "st001"
        ce_price = 100
        pe_price = 80

    request = DummyRequest()

    strategy_service.run("delta-neutral", request, mock_db)

    mock_signal_service.start.assert_called_once()