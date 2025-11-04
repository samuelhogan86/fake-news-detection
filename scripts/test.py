#importing libraries
import pandas as pd
from sklearn.model_selection import train_test_split #implementing soon
from download_data import prep_data

prep_data()

#loading datasets
fake_data = pd.read_csv('./data/Fake.csv')
real_data = pd.read_csv('./data/True.csv')

#adding labels
fake_data['label'] = 0
real_data['label'] = 1

#datasets include subject, date; keep only title, text. and our label
fake_data = fake_data[['title', 'text', 'label']]
real_data = real_data[['title', 'text', 'label']]

#combining datasets
comb_data = pd.concat([fake_data, real_data], ignore_index=True)

#shuffling the dataset
comb_data = comb_data.sample(frac=1, random_state=42).reset_index(drop=True)

#output for debug
print("Dataset shape:", comb_data.shape)
print(comb_data['label'].value_counts())
print(comb_data.head())

