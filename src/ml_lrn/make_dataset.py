import pandas as pd
from ml_lrn import config 

def load_dataset() -> pd.DataFrame:
    #iris_df = pd.read_csv('hf://datasets/scikit-learn/iris/Iris.csv')
    iris_df = pd.read_csv(config.DATA_DIR / 'raw/02_iris_classification_data.csv')

    return iris_df

def overview_dataset(df: pd.DataFrame) -> None:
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

