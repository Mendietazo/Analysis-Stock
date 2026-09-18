import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_percentage_error
from scipy.optimize import differential_evolution
from dataclasses import dataclass

@dataclass
class Prediction:
    y: list[float]
    parm: list[float]

def exp_func(vi,r,x):
    return (vi*(1+r)**x)

def exponencial_prediction(y_real, x):

    def ojective_exp_func(parm):
        y_pred = exp_func(parm[0],parm[1],x)
        error = mean_absolute_percentage_error(y_real, y_pred)
        return error

    bounds = [(y_real.iloc[0]*.1,y_real.iloc[0]*10),
              (0,0.001)]
    result = differential_evolution(ojective_exp_func,bounds)
    print(f'Valor inicial: {result.x[0]}')
    print(f'Tasa de crecimiento: {result.x[1]}')
    print(f'Best value: {result.fun}')
    y_pred = exp_func(result.x[0],result.x[1],x)
    return Prediction(y = y_pred,parm = result.x)