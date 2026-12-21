import pandas as pd
training_runs = [
    {"model": "baseline-v1", "epochs": 10, "accuracy": 0.78, "loss": 0.52},
    {"model": "resnet-tuned", "epochs": 25, "accuracy": 0.89, "loss": 0.31},
    {"model": "transformer-sm", "epochs": 30, "accuracy": 0.93, "loss": 0.21},
    {"model": "draft-exp", "epochs": 5, "accuracy": None, "loss": 0.68},
]
long_runs = [r["model"] for r in training_runs if r["epochs"] >= 20]
print("Runs with 20+ epochs:", long_runs)
df = pd.DataFrame(training_runs)
df["accuracy"]=df["accuracy"].fillna(df["accuracy"].mean())
#print(df)
mask = (df["accuracy"]>=0.85) & (df["loss"]<=0.40)
print(df[mask])