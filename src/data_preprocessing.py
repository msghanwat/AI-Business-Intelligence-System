import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df


def preprocess_data(df):

    df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)

    df = df.drop_duplicates()

    df = df.fillna(0)

    return df


if __name__ == "__main__":
    df = load_data("../data/cleaned_superstore.csv")
    df = preprocess_data(df)

    print(df.head())
