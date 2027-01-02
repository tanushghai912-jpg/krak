import pandas as pd
from sklearn.model_selection import train_test_split

labels = pd.read_csv("data/train/labels.csv")
train, val = train_test_split(
    labels, test_size=0.2, random_state=42,
    stratify=labels["safe_brand"])

print(len(train))
print(len(val))

corr=train['digits_correct']
dig=corr.mode()[0]
print(dig)

common= val['digits_correct']==dig
print(common.mean()*100)