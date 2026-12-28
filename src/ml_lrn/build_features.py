from pandas import DataFrame
from sklearn.model_selection import train_test_split

def prepare_features(df: DataFrame) -> DataFrame:
    prepared_features: DataFrame = df

    return prepared_features

def select_features(df: DataFrame) -> DataFrame:
    featured_df: DataFrame = df

    return featured_df

#def save_final_dataset(df_processed: DataFrame) -> None:
#    df_processed.to_csv('../../data/processed/01_iris.csv', index=False)

def rebuild_features(df: DataFrame, features_list: list[str], feature_target: list[str]) -> DataFrame:
    prepared_df: DataFrame = prepare_features(df[features_list])
    prepared_df[feature_target[0]] = df[feature_target[0]]
    final_df: DataFrame = select_features(prepared_df)

    return final_df

def split_dataset(df: DataFrame, features_list: list[str], feature_target: list[str]) -> tuple[DataFrame, DataFrame, DataFrame, DataFrame]:
    X: DataFrame = df[features_list]
    y: DataFrame = df[feature_target]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=19)

    return X_train, X_test, y_train, y_test
