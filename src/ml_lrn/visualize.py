from pandas import DataFrame
from sklearn.tree import plot_tree
import matplotlib.pyplot as plt

def visualize(model, df: DataFrame, target_name: str) -> None:
    plt.figure(figsize=(30, 20))
    plot_tree(model, filled=True, feature_names=df.drop(columns=[target_name]).columns.tolist(), class_names=model.classes_.tolist())
    plt.show()
    # print("Model type:", type(model))
    # print("Model classes:", model.classes_)
    # print("Model classes type:", type(model.classes_))
    # print("Target name:", target_name)
