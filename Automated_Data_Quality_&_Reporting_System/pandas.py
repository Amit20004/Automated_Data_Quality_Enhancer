import pandas as pd



def clean_data(file):
    df = pd.read_csv(file)
    data = pd.DataFrame(df)