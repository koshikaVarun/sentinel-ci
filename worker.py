import os
import sys

def check_status():
    return "HEALTHY"


def evaluate_latency(response_time_ms, threshold_ms=1500):
    if response_time_ms > threshold_ms:
        return "DEGRADED"
    return "HEALTHY"


def verify_api_key():
    key = os.environ.get("SENTINEL_API_KEY", "")
    return len(key) > 0


if __name__ == "__main__":
    print("Sentinel Status:", check_status())
    print("API Key Loaded:", verify_api_key())