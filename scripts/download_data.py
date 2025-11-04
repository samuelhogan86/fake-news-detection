import os
import gdown
import pandas as pd

my_dir = './data/'
fake_file = os.path.join(my_dir, 'Fake.csv')
real_file = os.path.join(my_dir, 'True.csv')

fake_url = 'https://drive.google.com/uc?id=1KTXHadztHtmPcBCzoxu6Er8c7ZPeFI7i'
real_url = 'https://drive.google.com/uc?id=1PWwgUHK3N6R-jkV2fDQ-SzZAAVTJPawb'

def prep_data():
    if not os.path.exists(my_dir):
        os.makedirs(my_dir)
    
    if not os.path.isfile(fake_file):
        print("Downloading Fake.csv")
        gdown.download(fake_url, fake_file, quiet=False)
    
    if not os.path.isfile(real_file):
        print("Downloading True.csv")
        gdown.download(real_url, real_file, quiet=False)

    print("All datasets loaded.")