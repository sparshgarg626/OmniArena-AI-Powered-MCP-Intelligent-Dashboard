import numpy as np
from sklearn.linear_model import LinearRegression

def generate_forecast(df, column, future_steps=30):

    data = df[column].dropna().values

    X = np.arange(len(data)).reshape(-1, 1)

    y = data

    model = LinearRegression()
    model.fit(X, y)

    future_x = np.arange(
        len(data),
        len(data) + future_steps
    ).reshape(-1, 1)

    predictions = model.predict(future_x)

    return predictions