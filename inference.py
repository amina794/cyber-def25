import os
import glob
import pandas as pd
import joblib

MODEL_PATH = "model.pkl"
INPUT_DIR = "/input/logs"
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "alerts.csv")

def load_model():
    print("[*] Loading model...")
    model = joblib.load(MODEL_PATH)
    return model

def analyze_logs(model):
    log_files = glob.glob(os.path.join(INPUT_DIR, "*.csv"))
    if not log_files:
        print("[!] No log files found in /input/logs")
        return

    all_alerts = []
    for log_file in log_files:
        print(f"[*] Analyzing: {log_file}")
        df = pd.read_csv(log_file)
        predictions = model.predict(df)
        df["threat_detected"] = predictions
        alerts = df[df["threat_detected"] == 1]
        all_alerts.append(alerts)

    if all_alerts:
        result = pd.concat(all_alerts)
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        result.to_csv(OUTPUT_FILE, index=False)
        print(f"[+] Alerts saved to {OUTPUT_FILE}")
    else:
        print("[+] No threats detected.")

if __name__ == "__main__":
    model = load_model()
    analyze_logs(model)
