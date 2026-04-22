import wfdb
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(
    BASE_DIR,
    "mit-bih-arrhythmia-database-1.0.0",
    "mit-bih-arrhythmia-database-1.0.0",
    "100"
)
def extract_rr():
    record = wfdb.rdrecord(DATA_PATH)
    annotation = wfdb.rdann(DATA_PATH, "atr")

    r_peaks = annotation.sample
    fs = record.fs

    rr_intervals = np.diff(r_peaks) / fs

    return rr_intervals

if __name__ == "__main__":
    rr = extract_rr()
    print("RR sample:", rr[:10])