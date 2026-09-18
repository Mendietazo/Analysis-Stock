import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_percentage_error
from scipy.optimize import differential_evolution
from dataclasses import dataclass

@dataclass
class Prediction:
    y: list[float]
    parm: list[float]

def exp_func(vi,r,c,x):
    return (vi*(1+r)**x+c)

def exponencial_prediction(y_real, x):
    """
    Create a model to describe the behavior of a price stock value

    Parameters
    ----------
    y_real : list[float]
        List with the real prices of the stock.
    x : list[int]
        List of integers enumerating each y_real value day.

    Returns
    -------
    Predition class
        .y list of prediction values.
        .parm list of parameters, you can use this in exp_func.
    """
    def ojective_exp_func(parm):
        y_pred = exp_func(parm[0],parm[1],parm[2],x)
        error = mean_absolute_percentage_error(y_real, y_pred)
        return error

    bounds = [(y_real.iloc[0]*.1,y_real.iloc[0]*10),
              (0,0.001),
              (0,y_real.iloc[0]*10)]
    result = differential_evolution(ojective_exp_func,bounds)
    print(f'Valor inicial: {result.x[0]}')
    print(f'Tasa de crecimiento: {result.x[1]}')
    print(f'Termino constante: {result.x[2]}')
    print(f'Best value: {result.fun}')
    y_pred = exp_func(result.x[0],result.x[1],result.x[2],x)
    return Prediction(y = y_pred,parm = result.x)