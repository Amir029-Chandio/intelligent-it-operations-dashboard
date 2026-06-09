def alert_severity(row):
    score = 0

    if row["cpu_usage"] > 80:
        score += 3
    if row["memory_usage"] > 75:
        score += 2
    if row["network_latency"] > 120:
        score += 2
    if row["server_load"] > 85:
        score += 3

    if score >= 7:
        return "CRITICAL"
    elif score >= 4:
        return "HIGH"
    elif score >= 2:
        return "MEDIUM"
    else:
        return "LOW"