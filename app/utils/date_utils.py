from datetime import datetime, timezone


def utc_now() -> datetime:
    """Return current UTC time"""
    return datetime.now(timezone.utc)


def format_ts(ts: datetime) -> str:
    """Format datetime for logs / API"""
    return ts.strftime("%Y-%m-%d %H:%M:%S")