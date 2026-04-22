import wfdb
record = wfdb.rdrecord("mit-bih-arrhythmia-database-1.0.0/mit-bih-arrhythmia-database-1.0.0/100")
annotation = wfdb.rdann("mit-bih-arrhythmia-database-1.0.0/mit-bih-arrhythmia-database-1.0.0/100", "atr")

print("Signal shape:", record.p_signal.shape)
print("First 10 annotations:", annotation.symbol[:10])