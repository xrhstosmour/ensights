"""Reading of timestamps that carry no offset.

Shop exports and reporting windows such as `2011-01-01` have no time zone, and
the `timestamptz` columns refuse a value without one. Reading them as UTC keeps
the shop's own clock time in every month, weekday and window. Converting from
the server's zone instead would move late sales into the next day and change
the published figures.
"""

from __future__ import annotations

from datetime import UTC
from datetime import datetime
from typing import Annotated

from pydantic import AfterValidator


def as_utc(moment: datetime) -> datetime:
    """Read a timestamp without an offset as UTC.

    Args:
        moment: Timestamp with or without an offset.

    Returns:
        The same clock time in UTC when there was no offset, else the
        timestamp unchanged.
    """
    return moment.replace(tzinfo=UTC) if moment.tzinfo is None else moment


Moment = Annotated[datetime, AfterValidator(as_utc)]
"""A request timestamp where a missing offset means UTC."""
