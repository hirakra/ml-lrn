from pandas import DataFrame

def drop_missing_val(df: DataFrame) -> DataFrame:
    df_1: DataFrame = df

    return df_1

def drop_outliers(df: DataFrame) -> DataFrame:
    df_1: DataFrame = df

    return df_1

def clean_dataset(df: DataFrame) -> DataFrame:
    df_1: DataFrame = drop_missing_val(df)
    df_2: DataFrame = drop_outliers(df_1)

    return df_2
