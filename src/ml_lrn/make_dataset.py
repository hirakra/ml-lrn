import pandas as pd
import matplotlib.pyplot as plt
from ml_lrn import config 

def load_dataset(file_name: str) -> pd.DataFrame:
    #iris_df = pd.read_csv('hf://datasets/scikit-learn/iris/Iris.csv')
    df = pd.read_csv(config.DATA_DIR / 'raw' / file_name)

    return df

def overview_dataset(df: pd.DataFrame, feature_target: str) -> None:
    plt.figure(figsize=(10, 6))
    for column in df.drop(feature_target, axis=1).columns:
        plt.scatter(df[column], df[feature_target], label=column)
    plt.xlabel('Feature List: ' + str(df.drop(feature_target, axis=1).columns))
    plt.ylabel('Feature Target: ' + feature_target)
    plt.title('Iris Dataset Overview')
    plt.legend()
    plt.show()
    print('\nDataset info: ')
    df.info()           
    print('\nDataset head: ')
    print(df.head())
    print('\nDataset describe: ')
    print(df.describe())
    print('\nDuplicated data: ')
    print(df.duplicated())
    cat_col = [col for col in df.columns if df[col].dtype == 'object']
    num_col = [col for col in df.columns if df[col].dtype != 'object']
    print('\nCategorical columns: ', cat_col)
    print('\nNumerical columns: ', num_col)
    print('\nUnique values in categorical columns:')
    print(df.nunique())
    miss_val_percent: float = round((df.isnull().sum() / df.shape[0]) * 100, 2)
    print('\nMissing values as percentage:\n', miss_val_percent)

