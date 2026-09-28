import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_percentage_error
from scipy.optimize import differential_evolution
from dataclasses import dataclass, field


def exp_func(parm, x):
    return parm[0] * (1 + parm[1]) ** x + parm[2]


@dataclass
class ExpModel:
    # Training attributes
    mi_: float = field(init=False)  # Monto inicial
    i_: float = field(init=False)  # Interés
    c_: float = field(init=False)  # Constante

    def fit(self, X, y):
        if isinstance(X, pd.DataFrame) == False:
            raise ValueError("X must be a pd.DataFrame object")
        if isinstance(y, pd.DataFrame) == False:
            raise ValueError("y must be a pd.DataFrame object")
        X, y = X.iloc[:, 0].to_numpy(), y.iloc[:, 0].to_numpy()

        def ojective_exp_func(parm):
            y_pred = exp_func(parm, X)
            error = mean_absolute_percentage_error(y, y_pred)
            return error

        bounds = [(y[0] * 0.1, y[0] * 10), (0, 0.001), (0, y[0] * 10)]
        result = differential_evolution(ojective_exp_func, bounds)
        print("Modelo entrenado")
        self.mi_ = result.x[0]
        self.i_ = result.x[1]
        self.c_ = result.x[2]
        return self

    def predict(self, X):
        return exp_func(parm=[self.mi_, self.i_, self.c_], x=X.to_numpy().ravel())
