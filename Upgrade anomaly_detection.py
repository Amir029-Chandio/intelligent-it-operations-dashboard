from sklearn.ensemble import IsolationForest

def detect_anomalies(df):
    features = ["cpu_usage", "memory_usage", "network_latency", "server_load"]

    model = IsolationForest(contamination=0.05, random_state=42)
    df["anomaly"] = model.fit_predict(df[features])

    df["anomaly"] = df["anomaly"].apply(lambda x: 1 if x == -1 else 0)

    return df