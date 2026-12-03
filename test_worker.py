from worker import check_status, evaluate_latency


def test_check_status():
    assert check_status() == "HEALTHY"


def test_latency_within_sla():
    assert evaluate_latency(250) == "HEALTHY"


def test_latency_breaches_sla():
    assert evaluate_latency(1800) == "DEGRADED"