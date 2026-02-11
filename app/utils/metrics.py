from prometheus_client import Counter, Histogram

# HTTP metrics
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency",
    ["endpoint"]
)

# Strategy metrics
STRATEGY_START_COUNT = Counter(
    "strategy_start_total",
    "Total strategies started",
    ["strategy_name"]
)

STRATEGY_STOP_COUNT = Counter(
    "strategy_stop_total",
    "Total strategies stopped",
    ["strategy_id"]
)