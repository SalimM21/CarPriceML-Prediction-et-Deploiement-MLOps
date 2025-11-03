
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np

def evaluate_regression(model, X_test, y_test):
    if len(y_test) == 0:
        return {'rmse': None, 'mae': None, 'r2': None}
    preds = model.predict(X_test)
    rmse = mean_squared_error(y_test, preds, squared=False)
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)
    return {'rmse': float(rmse), 'mae': float(mae), 'r2': float(r2)}
