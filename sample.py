from sklearn.dataset import load_iris
from sklearn.model_selection import train_test_split

iris = load_iris(as_frame = True)
x = iris.data
y = iris.target

X_train, X_test , y_train, y_test= train_test_split(X,y,)
