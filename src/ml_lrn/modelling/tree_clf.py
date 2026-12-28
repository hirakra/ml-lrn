from pandas import DataFrame
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def train_model(X_train: DataFrame, y_train: DataFrame) -> DecisionTreeClassifier:
    clf: DecisionTreeClassifier = DecisionTreeClassifier(random_state=19)

    trained_model: DecisionTreeClassifier = clf.fit(X_train, y_train)

    return trained_model

def predict_model(trained_model: DecisionTreeClassifier, X_test: DataFrame, y_test: DataFrame):
    y_pred = trained_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    return accuracy
