import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import matplotlib.dates as mdates
import seaborn as sns
from stock_analysis.config import OUTPUT_DIR
from stock_analysis.predicting import ExpModel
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


def plot_stock(df, predict = False):
    """
    Plotting all the data of stock data

        Parameters
    ----------
    df : DataFrame
        Read of Processed Data, only have Date and ticker Columns.
    predict : bool
        It draw a prediction with all data.
    """
    sns.lineplot(df, x="Date", y=df.iloc[:, 0])
    if predict:
        model = ExpModel()
        model.fit(df[['day_no']], y = df.iloc[:,[0]])
        y_pred = model.predict(df[['day_no']])
        sns.lineplot(x = df.index, y = y_pred, color = "#f5610c")    
    plt.show()


def plot_presale_stock(
    stock_data, presale_data, ticker, percentages=False, adjust_axes=False, save=False
):
    n_games = len(presale_data)
    fig, ax = plt.subplots(n_games + 1, 1, figsize=(8, 4 + 1.5 * n_games))
    fig.suptitle(f"{presale_data['Publisher'][0]} stock ({ticker})")
    ax[0].plot(stock_data.index, stock_data.iloc[:, 0], color="k")
    ymin_list = []
    ymax_list = []

    for i in range(n_games):
        presale_date = presale_data["Presale_Date"][i]
        launch_date = presale_data["Launch_Date"][i]
        ax[0].axvline(x=presale_date, color=colors[i][0:3] + (0.5,))
        ax[0].axvline(x=launch_date, color=colors[i])

        index_aux = (stock_data.index >= presale_date - pd.Timedelta(days=20)) & (
            stock_data.index <= launch_date + pd.Timedelta(days=60)
        )
        stock_aux = stock_data.loc[index_aux, stock_data.columns[0]]

        # If percetage is True
        if percentages:
            stock_value_on_presale_date = float(
                pd.Series(stock_aux.loc[presale_date]).iloc[0]
            )
            ax[i + 1].plot(
                stock_aux.index,
                stock_aux / stock_value_on_presale_date,
                color="k",
            )
            max_values = (
                stock_aux[stock_aux == stock_aux.loc[presale_date:launch_date].max()]
                / stock_value_on_presale_date
            )
            min_values = (
                stock_aux[stock_aux == stock_aux.loc[presale_date:launch_date].min()]
                / stock_value_on_presale_date
            )
            ax[i + 1].scatter(x=min_values.index, y=min_values, color="red")
            ax[i + 1].scatter(x=max_values.index, y=max_values, color="green")
            ax[i + 1].text(
                x=min_values.index[0],
                y=min_values.iloc[0],
                s=f"{min_values.iloc[0] * 100:.2f}%",
                ha="right",
                va="top",
                color="black",
                fontsize=8,
                fontfamily="sans-serif",
            )
            ax[i + 1].text(
                x=max_values.index[0],
                y=max_values.iloc[0],
                s=f" {max_values.iloc[0] * 100:.2f}%",
                ha="left",
                va="center",
                color="black",
                fontsize=8,
                fontfamily="sans-serif",
            )
            if stock_aux.index[-1] < launch_date:
                last_value = (
                    (stock_aux/stock_value_on_presale_date)
                )
                ax[i + 1].scatter(x=last_value.index[-1],
                                  y=last_value.iloc[-1],
                                  color="dimgray",
                                  sizes = [30])
                ax[i + 1].text(
                    x=last_value.index[-1],
                    y=last_value.iloc[-1],
                    s=f" {last_value.iloc[-1] * 100:.2f}%",
                    ha="left",
                    va="center",
                    color="black",
                    fontsize=8,
                    fontfamily="sans-serif",
                )
            ymin_list = ymin_list + [ax[i + 1].axis()[2]]
            ymax_list = ymax_list + [ax[i + 1].axis()[3]]
        else:
            ax[i + 1].plot(
                stock_data.index[index_aux], stock_data[index_aux], color="k"
            )
        ax[i + 1].set_title(f"{presale_data['Game'][i]}")
        ax[i + 1].axhline(y=1, color = (0.50, 0.50, 0.50, 0.2))
        ax[i + 1].axvline(x=presale_date, color=colors[i][0:3] + (0.5,))
        ax[i + 1].axvline(x=launch_date, color=colors[i])
        ax[i + 1].text(
            x=presale_date,
            y=0.5,
            transform=ax[i + 1].get_xaxis_transform(),
            s="Presale date",
            rotation=90,
            ha="right",
            va="center",
            color=colors[i][0:3],
            fontsize=8,
            fontfamily="sans-serif",
        )
        ax[i + 1].text(
            x=launch_date,
            y=0.5,
            transform=ax[i + 1].get_xaxis_transform(),
            s="Launch date",
            rotation=90,
            ha="right",
            va="center",
            color=colors[i][0:3],
            fontsize=8,
            fontfamily="sans-serif",
        )
    if adjust_axes:
        for i in range(n_games):
            ax[i + 1].set_ylim(min(ymin_list), max(ymax_list))
            ax[i + 1].yaxis.set_major_formatter(PercentFormatter(1))
    fig.tight_layout()
    if save:
        folder = OUTPUT_DIR / "figures"
        folder.mkdir(parents=True, exist_ok=True)
        plt.savefig(folder / f"{ticker} comparation dates.png", dpi=300)
    plt.show()


def table_presale_stock(stock_data, presale_data, ticker, save=False):
    presale_data = presale_data.copy()
    stock_data = stock_data.iloc[:, 0]
    max_date = max(stock_data.index)
    n_days = (
        presale_data["Launch_Date"] - presale_data["Presale_Date"]
    ) / np.timedelta64(1, "D")
    presale_data.loc[presale_data["Launch_Date"] > max_date, "Launch_Date"] = max_date

    presale_data["Presale Stock price"] = stock_data[
        stock_data.index.isin(presale_data["Presale_Date"])
    ].to_list()
    presale_data["Launch Stock price"] = stock_data[
        stock_data.index.isin(presale_data["Launch_Date"])
    ].to_list()
    presale_data["Growing"] = (
        presale_data["Launch Stock price"] - presale_data["Presale Stock price"]
    ) / presale_data["Presale Stock price"]
    presale_data["Annual growth"] = (
        (360 / n_days)
        * (presale_data["Launch Stock price"] - presale_data["Presale Stock price"])
        / presale_data["Presale Stock price"]
    )
    presale_data.head()
    presale_data[["Growing", "Annual growth"]] = presale_data[
        ["Growing", "Annual growth"]
    ].map("{:.2%}".format)

    if save:
        folder = OUTPUT_DIR / "figures"
        folder.mkdir(parents=True, exist_ok=True)
        dfi.export(
            presale_data[["Game", "Growing", "Annual growth"]].style.hide(axis="index"),
            folder / f"{ticker} tabla.png",
            table_conversion="matplotlib",
        )
    return presale_data[["Game", "Growing", "Annual growth"]]

def predicting_plot(stock_data: pd.DataFrame,
                    start_training : datetime | None = None,
                    end_training : datetime | None = None,
                    start_predicting : detetime | None = None,
                    end_predicting : datetime | None = None,
                    ax : plt.Axes | None = None) -> plt.Axes:

    training_index = [True]*len(stock_data)
    if start_training is not None:
        training_index &= (stock_data.index > start_training)
    if end_training is not None:
        training_index &= (stock_data.index < end_training)

    predicting_index = [True]*len(stock_data)
    if start_predicting is not None:
        predicting_index &= (stock_data.index > start_predicting)
    if end_predicting is not None:
        predicting_index &= (stock_data.index < end_predicting)
    
    model = ExpModel()
    model.fit(stock_data[['day_no']][training_index], y = stock_data.iloc[:,[0]][training_index])
    y_pred = model.predict(stock_data[['day_no']][predicting_index])

    if ax is None:
        _, ax = plt.subplots()

    sns.lineplot(x = stock_data.index[predicting_index],
                 y = y_pred[predicting_index])
    return ax
    

# def plot_analysis_collection(stock_data, ticker):
#     y_real = stock_data[ticker]
#     x = stock_data['day_number']
#     y_pred = exponencial_prediction(y_real,x).y
#     x_dates = stock_data.index
#     fig, ax = plt.subplots(3,2,figsize=(12, 12))
#     fig.suptitle(f"{ticker} stock analysis", fontsize=16, fontweight="bold")
#     # Gráfico 1
#     sns.lineplot(x = x_dates,
#                 y = y_real,
#                 ax = ax[0,0])
#     sns.lineplot(x = x_dates,
#                 y = y_pred,
#                 ax = ax[0,0])
#     # Gráfico 2
#     sns.lineplot(x = x_dates[-60:],
#                 y = y_real[-60:],
#                 ax = ax[0,1])
#     sns.lineplot(x = x_dates[-60:],
#                 y = y_pred[-60:],
#                 ax = ax[0,1])
#     ax[0,1].xaxis.set_major_locator(mdates.MonthLocator())
#     ax[0,1].xaxis.set_major_formatter(mdates.DateFormatter("%b"))
#     # Gráfico 3
#     sns.lineplot(x=x_dates,
#                 y=(y_real-y_pred)/y_real,
#                 ax = ax[1,0])
#     sns.lineplot(x=x_dates,
#                 y=np.mean((y_real-y_pred)/y_real),
#                 ax = ax[1,0])
#     #Gráfico 4
#     ax[1,1].text(
#         0.1, 0.75,
#         f"Valor actual ${y_real.iloc[-1]:.2f}",
#         ha="left",
#         va="center",
#         fontsize=16
#     )
#     ax[1,1].text(
#         0.1, 0.55,
#         f"Valor estimado ${y_pred.iloc[-1]:.2f}",
#         ha="left",
#         va="center",
#         fontsize=16
#     )
#     ax[1,1].text(
#         0.1, 0.25,
#         f"Ganancia estimada ${y_pred.iloc[-1]-y_real.iloc[-1]:.2f} ({100*(y_pred.iloc[-1]-y_real.iloc[-1])/y_real.iloc[-1]:.2f}%)",
#         ha="left",
#         va="center",
#         fontsize=16
#     )
#     ax[1,1].axis("off")
#     # Gráfico 5
#     sns.histplot(y = (y_real-y_pred)/y_real,
#                 ax = ax[2,0])
#     ax[2,0].axhline(y=((y_real-y_pred)/y_real).iloc[-1],
#                     linestyle="--",
#                     color="red",
#                     alpha=1.0)
#     # Gráfico 6
#     sns.boxplot((y_real-y_pred)/y_real,
#             ax = ax[2,1])
#     ax[2,1].axhline(y=((y_real-y_pred)/y_real).iloc[-1],
#                     linestyle="--",
#                     color="red",
#                     alpha=1.0)
#     # y_lim = list(abs(y) for y in ax[1,0].get_ylim())
#     # ax[1,0].set_ylim(-max(y_lim),max(y_lim))
#     ax[0, 0].set_title("Stock value")
#     ax[0, 1].set_title("Stock value (last three months)")
#     ax[2, 1].set_title("Annual growth boxplot")
#     ax[0, 1].set_xlabel("")
#     ax[0, 0].set_xlabel("")
#     plt.tight_layout()
#     plt.show()
