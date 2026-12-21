"""Tests for reading timestamps that carry no offset."""

from __future__ import annotations

from datetime import UTC
from datetime import datetime
from datetime import timedelta
from datetime import timezone

import pytest

from app.ingestion.normalisation import parse_datetime
from app.schemas.ingestion import TransactionLineIn

ATHENS_SUMMER = timezone(timedelta(hours=3))


class TestTimestampsWithoutAnOffset:
    """A shop's clock time is kept, whichever way it reaches the platform."""

    @pytest.mark.parametrize(
        "raw",
        [
            "2024-03-01T23:30:00",
            "2024-03-01 23:30:00",
            datetime(2024, 3, 1, 23, 30),  # noqa: DTZ001
        ],
    )
    def test_a_source_time_without_an_offset_is_utc(self, raw: object) -> None:
        """A late sale stays on its own day."""
        assert parse_datetime(raw) == datetime(2024, 3, 1, 23, 30, tzinfo=UTC)

    def test_a_source_time_with_an_offset_keeps_it(self) -> None:
        """An offset the shop sent is never replaced by UTC."""
        parsed = parse_datetime("2024-07-01T02:30:00+03:00")
        assert parsed == datetime(2024, 7, 1, 2, 30, tzinfo=ATHENS_SUMMER)

    @pytest.mark.parametrize(
        ("sent", "expected"),
        [
            ("2024-03-01T23:30:00", datetime(2024, 3, 1, 23, 30, tzinfo=UTC)),
            ("2024-07-01T02:30:00+03:00", datetime(2024, 6, 30, 23, 30, tzinfo=UTC)),
        ],
    )
    def test_a_pushed_line_follows_the_same_rule(
        self, sent: str, expected: datetime
    ) -> None:
        """The API and the file adapters agree on what a bare time means."""
        line = TransactionLineIn.model_validate(
            {
                "order_number": "SO-1",
                "ordered_at": sent,
                "stock_code": "SKU-1",
                "quantity": 1,
                "unit_price": "1.00",
            }
        )
        assert line.ordered_at == expected
