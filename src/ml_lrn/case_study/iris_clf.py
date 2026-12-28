from pandas import DataFrame
from ml_lrn import preprocess_dataset, make_dataset, build_features, visualize
from ml_lrn.modelling import tree_clf

def tree_classify()
    df: DataFrame = make_dataset.load_dataset()
    df_1: DataFrame = preprocess_dataset.clean_dataset(df)
    features_list: list[str] = ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']
    feature_target: list[str] = ['Species']
    df_2: DataFrame = build_features.rebuild_features(df_1, features_list, feature_target)
    X_train, X_test, y_train, y_test = build_features.split_dataset(df_2, features_list, feature_target)
    trained_model = tree_clf.train_model(X_train, y_train)
    predict_result = tree_clf.predict_model(trained_model, X_test, y_test)

    print('Raw dataset:')
    make_dataset.overview_dataset(df)
    print('\nProcessed dataset(cleaned & builded features):')
    make_dataset.overview_dataset(df_2)
    print(f'\nPredict model result: {predict_result}\n')
    visualize.visualize(trained_model, df_2, 'Species')

def run(model: str) -> None:
    match model:
        case 'dcsn_tree_clf':
            tree_classify()
        case _:
            print('Unknown Model.')
