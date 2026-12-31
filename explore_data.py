import pandas as pd

train = pd.read_csv("data/train/labels.csv")
brand_x = pd.read_csv("data/brand_x_examples/labels.csv")

print(train.shape)
print(train.head())
print(brand_x.shape)
print(brand_x.head())

print(train["digits_correct"].value_counts().sort_index())
print(train["technician"].value_counts())