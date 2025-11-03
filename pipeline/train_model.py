
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from pipeline.preprocessing import preprocess_dataframe, build_preprocessor
import pandas as pd
import json
from pipeline.utils import save_model, load_data, evaluate_regression

def train(input_csv='data/processed/cars_clean.csv', output_model='models/rf_model.joblib'):
    df = load_data(input_csv)
    df = preprocess_dataframe(df)

    # simple feature selection example (won't run if data empty)
    features = ['year','mileage','engine_power']
    for f in features:
        if f not in df.columns:
            df[f] = 0

    X = df[features]
    y = df['price_mad'] if 'price_mad' in df.columns else df.get('price', 0)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    save_model(model, output_model)
    metrics = evaluate_regression(model, X_test, y_test)
    with open(output_model + '.metadata.json', 'w') as f:
        json.dump(metrics, f)

if __name__ == '__main__':
    train()
