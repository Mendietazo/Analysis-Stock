import matplotlib.pyplot as plt
from src.config import SRC_DIR, PROJECT_DIR, RAW_DIR, PROCESSED_DIR, OUTPUT_DIR
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import dataframe_image as dfi

colors = [
    (1.00, 0.00, 0.00, 1.0),  # rojo
    (0.00, 1.00, 0.00, 1.0),  # verde
    (0.00, 0.00, 1.00, 1.0),  # azul
#    (1.00, 1.00, 0.00, 1.0),  # amarillo
    (1.00, 0.00, 1.00, 1.0),  # magenta
    (0.00, 1.00, 1.00, 1.0),  # cyan
    (1.00, 0.50, 0.00, 1.0),  # naranja
    (0.50, 0.00, 0.50, 1.0),  # púrpura
    (0.60, 0.30, 0.00, 1.0),  # café
    (1.00, 0.75, 0.80, 1.0),  # rosa
    (0.50, 0.50, 0.50, 1.0),  # gris
    (0.50, 1.00, 0.00, 1.0),  # verde lima
    (0.00, 0.50, 0.50, 1.0),  # teal
    (0.00, 0.00, 0.50, 1.0),  # azul marino
    (0.50, 0.00, 0.00, 1.0),  # rojo oscuro
    (0.00, 0.50, 0.00, 1.0),  # verde oscuro
    (0.75, 0.75, 0.00, 1.0),  # oliva
    (0.75, 0.25, 0.75, 1.0),  # violeta claro
    (0.25, 0.75, 0.75, 1.0),  # turquesa
    (1.00, 0.84, 0.00, 1.0),  # dorado
    (0.80, 0.40, 0.00, 1.0),  # cobre
    (0.54, 0.17, 0.89, 1.0),  # azul violeta
    (0.18, 0.55, 0.34, 1.0),  # verde mar
    (0.86, 0.08, 0.24, 1.0),  # carmesí
    (0.25, 0.41, 0.88, 1.0),  # azul real
    (1.00, 0.39, 0.28, 1.0),  # tomate
    (0.13, 0.70, 0.67, 1.0),  # aguamarina
    (0.58, 0.00, 0.83, 1.0),  # violeta oscuro
    (0.96, 0.64, 0.38, 1.0),  # arena
    (0.20, 0.80, 0.20, 1.0),  # verde brillante
]

def plot_stock(df):
    plt.figure()
    plt.plot(df.Date,
            df.iloc[:,1],
            color = 'k')
    plt.show()

def plot_presale_stock(stock_data,presale_data,ticker,save = False):
    n_games = len(presale_data)
    fig, ax = plt.subplots(n_games + 1,
                           1,
                           figsize = (8, 4+1.5*n_games))
    fig.suptitle(f'{presale_data['Publisher'][0]} stock ({ticker})')
    ax[0].plot(stock_data.index,stock_data.iloc[:,0], color = 'k')

    for i in range(n_games):
        ax[0].axvline(x = presale_data['Presale_Date'][i],color = colors[i][0:3]+(.5,))
        ax[0].axvline(x = presale_data['Launch_Date'][i],color = colors[i])

        index_aux =  ((stock_data.index >= presale_data['Presale_Date'][i]-pd.Timedelta(days = 10)) & (stock_data.index <= presale_data['Launch_Date'][i]+pd.Timedelta(days = 10)))
        ax[i+1].plot(stock_data.index[index_aux],stock_data[index_aux],color = 'k')
        ax[i+1].set_title(f'{presale_data['Game'][i]}')
        ax[i+1].axvline(x = presale_data['Presale_Date'][i],color = colors[i][0:3]+(.5,))
        ax[i+1].axvline(x = presale_data['Launch_Date'][i],color = colors[i])
        ax[i+1].text(x = presale_data['Presale_Date'][i],
                    y = .5,
                    transform=ax[i+1].get_xaxis_transform(),
                    s ='Presale date',
                    rotation = 90,
                    ha='right',
                    va='center',
                    color = colors[i][0:3],
                    fontsize = 8,
                    fontfamily = 'sans-serif'
                    )
        ax[i+1].text(x = presale_data['Launch_Date'][i],
                    y = .5,
                    transform=ax[i+1].get_xaxis_transform(),
                    s ='Launch date',
                    rotation = 90,
                    ha='right',
                    va='center',
                    color = colors[i][0:3],
                    fontsize = 8,
                    fontfamily = 'sans-serif'
                    )
    fig.tight_layout()
    if save == True:
        folder = OUTPUT_DIR / "figures"
        folder.mkdir(parents=True, exist_ok=True)
        plt.savefig(folder / f'{ticker} comparation dates.png',dpi = 300)
    plt.show()

def table_presale_stock(stock_data,presale_data,ticker,save = False):
    stock_data = stock_data.iloc[:,0]
    max_date = max(stock_data.index)
    n_days = (presale_data['Launch_Date']-presale_data['Presale_Date'])/np.timedelta64(1, 'D')
    presale_data.loc[presale_data["Launch_Date"] > max_date, "Launch_Date"] = max_date

    presale_data['Presale Stock price'] = stock_data[stock_data.index.isin(presale_data['Presale_Date'])].to_list()
    presale_data['Launch Stock price'] = stock_data[stock_data.index.isin(presale_data['Launch_Date'])].to_list()
    presale_data['Growing'] = (presale_data['Launch Stock price']-presale_data['Presale Stock price'])/presale_data['Presale Stock price']
    presale_data['Annual growth'] =  (360/n_days)*(presale_data['Launch Stock price']-presale_data['Presale Stock price'])/presale_data['Presale Stock price']
    presale_data.head()
    presale_data[['Growing','Annual growth']] = presale_data[['Growing','Annual growth']].map('{:.2%}'.format)

    if save == True:
        folder = OUTPUT_DIR / "figures"
        folder.mkdir(parents=True, exist_ok=True)
        dfi.export(
            presale_data[['Game','Growing','Annual growth']].style.hide(axis="index"),
            folder / f'{ticker} tabla.png',
            table_conversion='matplotlib'
        )
    return(presale_data[['Game','Growing','Annual growth']])
