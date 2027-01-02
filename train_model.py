import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

labels = pd.read_csv("data/train/labels.csv")
features = np.load("data/features.npy")

train, val, train_x, val_x = train_test_split(
    labels, features, test_size=0.2, random_state=42,
    stratify=labels["safe_brand"])

model = RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=42)
model.fit(train_x, train["digits_correct"])

train_right = model.predict(train_x) == train["digits_correct"]
val_right = model.predict(val_x) == val["digits_correct"]

print("train score:", train_right.mean() * 100)
print("val score:", val_right.mean() * 100)
print(val_right.groupby(val["safe_brand"]).mean() * 100)