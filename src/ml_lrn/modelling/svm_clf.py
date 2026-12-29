from pandas import DataFrame
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

def train_model(X_train: DataFrame, y_train: DataFrame) -> SVC:
    clf: SVC = SVC(random_state=19)
    trained_model: SVC = clf.fit(X_train, y_train)

    return trained_model

def predict_model(trained_model: SVC, X_test: DataFrame, y_test: DataFrame):
    y_pred = trained_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    return accuracy
