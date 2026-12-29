from pandas import DataFrame
from ml_lrn import preprocess_dataset, make_dataset, build_features, visualize
from ml_lrn.modelling import tree_clf, svm_clf

features_list: list[str] = ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']
feature_target: list[str] = ['Species']

def tree_classify() -> None:
    df: DataFrame = make_dataset.load_dataset('02_iris_classification_data.csv')
    df_1: DataFrame = preprocess_dataset.clean_dataset(df)
    df_2: DataFrame = build_features.rebuild_features(df_1, features_list, feature_target)
    X_train, X_test, y_train, y_test = build_features.split_dataset(df_2, features_list, feature_target)
    trained_model = tree_clf.train_model(X_train, y_train)
    predict_result = tree_clf.predict_model(trained_model, X_test, y_test)

    print('Raw dataset:')
    make_dataset.overview_dataset(df, feature_target[0])
    print('\nProcessed dataset(cleaned & builded features):')
    make_dataset.overview_dataset(df_2, feature_target[0])
    print(f'\nPredict model result: {predict_result}\n')
    visualize.visualize(trained_model, df_2, 'Species')

def svm_classify() -> None:
    df: DataFrame = make_dataset.load_dataset('02_iris_classification_data.csv')
    df_1: DataFrame = preprocess_dataset.clean_dataset(df)
    df_2: DataFrame = build_features.rebuild_features(df_1, features_list, feature_target)
    X_train, X_test, y_train, y_test = build_features.split_dataset(df_2, features_list, feature_target)
    trained_model = svm_clf.train_model(X_train, y_train)
    predict_result = svm_clf.predict_model(trained_model, X_test, y_test)

    print('Raw dataset:')
    make_dataset.overview_dataset(df, feature_target[0])
    print('\nProcessed dataset(cleaned & builded features):')
    make_dataset.overview_dataset(df_2, feature_target[0])
    print(f'\nPredict model result: {predict_result}\n')
    # visualize.visualize(trained_model, df_2, 'Species')

def run(model: str) -> None:
    match model:
        case 'dcsn_tree_clf':
            tree_classify()
        case 'svm_clf':
            svm_classify()
        case _:
            print('Unknown Model.')
