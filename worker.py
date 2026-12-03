def check_status():
    return "HEALTHY"


def evaluate_latency(response_time_ms, threshold_ms=1500):
    if response_time_ms > threshold_ms:
        return "DEGRADED"
    return "HEALTHY"


if __name__ == "__main__":
    print("Sentinel Status:", check_status())