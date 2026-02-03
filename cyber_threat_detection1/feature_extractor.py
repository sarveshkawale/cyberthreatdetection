def extract_features(log_text):
    return {
        "failed_login": 1 if log_text.count("FAILED_LOGIN") > 3 else 0,
        "high_traffic": 1 if log_text.count("HIGH_TRAFFIC") > 2 else 0,
        "suspicious_ip": 1 if "SUSPICIOUS_IP" in log_text else 0
    }
