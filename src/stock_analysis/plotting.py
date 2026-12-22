import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from datetime import datetime
import seaborn as sns
from stock_analysis.config import OUTPUT_DIR
from stock_analysis.predicting import ExpModel
import numpy as np
import pandas as pd
import dataframe_image as dfi
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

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
colors2 = ["#636EFA", "#EF553B", "#00CC96", "#AB63FA"]


def plot_stock(df, predict=False):
    """
    Plotting all the data of stock data

        Parameters
    ----------
    df : DataFrame
        Read of Processed Data, only have Date and ticker Columns.
    predict : bool
        It draw a prediction with all data.
    """
    fig = px.line(df, x=df.index, y=df.iloc[:, 0])
    if predict:
        model = ExpModel()
        model.fit(df[["day_no"]], y=df.iloc[:, [0]])
        y_pred = model.predict(df[["day_no"]])
        print(y_pred)
        fig.add_scatter(x=df.index, y=y_pred, mode="lines", line=dict(color="#f5610c"))
    fig.show()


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
                last_value = stock_aux / stock_value_on_presale_date
                ax[i + 1].scatter(
                    x=last_value.index[-1],
                    y=last_value.iloc[-1],
                    color="dimgray",
                    sizes=[30],
                )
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
        ax[i + 1].axhline(y=1, color=(0.50, 0.50, 0.50, 0.2))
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


def predicting_plot(
    stock_data: pd.DataFrame,
    start_training: datetime | None = None,
    end_training: datetime | None = None,
    start_predicting: datetime | None = None,
    end_predicting: datetime | None = None,
    ax: plt.Axes | None = None,
) -> plt.Axes:

    training_index = [True] * len(stock_data)
    if start_training is not None:
        training_index &= stock_data.index > start_training
    if end_training is not None:
        training_index &= stock_data.index < end_training

    predicting_index = [True] * len(stock_data)
    if start_predicting is not None:
        predicting_index &= stock_data.index > start_predicting
    if end_predicting is not None:
        predicting_index &= stock_data.index < end_predicting

    model = ExpModel()
    model.fit(
        stock_data[["day_no"]][training_index],
        y=stock_data.iloc[:, [0]][training_index],
    )
    y_pred = model.predict(stock_data[["day_no"]][predicting_index])

    if ax is None:
        _, ax = plt.subplots()

    sns.lineplot(x=stock_data.index[predicting_index], y=y_pred[predicting_index])
    return ax


# 02 Individual Stock Analysis
def individual_stock_analysis(stock_data, y_pred, model, ticker):
    x_dates = stock_data.index
    y_real = stock_data[ticker]

    fig = make_subplots(
        rows=3,
        cols=2,
        subplot_titles=(
            f"{ticker} value",
            f"Last 3 months {ticker} value",
            "Model MAPE (last 3 months)",
            "",
            "MAPE distribution",
            "MAPE boxplot",
        ),
        specs=[
            [{"type": "xy"}, {"type": "xy"}],
            [{"type": "xy"}, {"type": "table"}],
            [{"type": "xy"}, {"type": "xy"}],
        ],
        vertical_spacing=0.05,
        horizontal_spacing=0.08,
    )

    # First plot
    fig.add_trace(go.Scatter(x=x_dates, y=y_real, name=f"{ticker} value"), row=1, col=1)
    fig.add_trace(
        go.Scatter(x=x_dates, y=y_pred, name=f"{ticker} by model"), row=1, col=1
    )

    # Second plot
    fig.add_trace(
        go.Scatter(
            x=x_dates[-60:],
            y=y_real[-60:],
            name=f"Last 3 months {ticker} value",
            line=dict(color=colors2[0], width=2),
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Scatter(
            x=x_dates[-60:],
            y=y_pred[-60:],
            name=f"Last 3 months {ticker} by model",
            line=dict(color=colors2[1], width=2),
        ),
        row=1,
        col=2,
    )

    # Third plot
    fig.add_trace(
        go.Scatter(
            x=x_dates,
            y=(y_real - y_pred) / y_real,
            name=f"Last 3 months {ticker} value",
            line=dict(color=colors2[0], width=2),
        ),
        row=2,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=x_dates,
            y=np.ones(len(x_dates)) * np.mean((y_real - y_pred) / y_real),
            name=f"Last 3 months {ticker} value",
            line=dict(color=colors2[1], width=2),
        ),
        row=2,
        col=1,
    )

    # Fourth plot
    q1, q2, q3 = np.percentile((y_pred - y_real) / y_pred, [25, 50, 75])
    fig.add_trace(
        go.Table(
            header=dict(values=["Value", "Price"]),
            cells=dict(
                values=[
                    [
                        "Present",
                        "By model",
                        "Revenue",
                        "Revenue %",
                        "Q1 Price",
                        "Q2 Price",
                        "Q3 Price",
                        "Annual Growth",
                    ],
                    [
                        y_real.iloc[-1],
                        y_pred[-1],
                        y_pred[-1] - y_real.iloc[-1],
                        (y_pred[-1] - y_real.iloc[-1]) / y_pred[-1],
                        y_pred[-1] * (1 + q1),
                        y_pred[-1] * (1 + q2),
                        y_pred[-1] * (1 + q3),
                        (1 + model.i_) ** 365 - 1,
                    ],
                ],
                format=[
                    None,
                    [
                        "$,.2f",
                        "$,.2f",
                        "$,.2f",
                        ".2%",
                        "$,.2f",
                        "$,.2f",
                        "$,.2f",
                        ".2%",
                    ],
                ],
            ),
        ),
        row=2,
        col=2,
    )

    # Fifth graph
    fig.add_trace(
        go.Histogram(
            y=(y_real - y_pred) / y_real,
            name="Frecuencia",
            orientation="h",
            marker_color=colors2[0],
        ),
        row=3,
        col=1,
    )
    fig.add_hline(
        y=((y_real - y_pred) / y_real).iloc[-1],
        line_color=colors2[1],
        line_width=2,
        line_dash="dash",
        row=3,
        col=1,
    )
    fig.add_hline(y=0, line_color="black", line_width=1, line_dash="dash", row=3, col=1)
    # Sixth graph
    fig.add_trace(
        go.Box(
            y=(y_real - y_pred) / y_real, name="Distribución", marker_color="#636EFA"
        ),
        row=3,
        col=2,
    )
    fig.add_hline(
        y=((y_real - y_pred) / y_real).iloc[-1],
        line_color=colors2[1],
        line_width=2,
        line_dash="dash",
        row=3,
        col=2,
    )
    # general settings
    fig.update_layout(title=f"{ticker} analysis", height=1000, showlegend=False)
    fig.update_traces(
        domain=dict(y=[0.38, 0.62]),
        selector=dict(type="table"),
    )
    fig.show()


# 03 Multiple Stock Analysis
def scatter_stock_plot(df):
    fig = px.scatter(
        df,
        x="Desviación estandar",
        y="tasa de crecimiento anual",
        text="ticker",
        color="ticker",
        template="simple_white",
    )
    fig.update_traces(textposition="middle right", showlegend=False)
    fig.update_layout(
        template="simple_white",
        xaxis=dict(
            showgrid=True,
            gridcolor="lightgray",
            gridwidth=0.5,
            showline=True,
            linecolor="black",
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="lightgray",
            gridwidth=0.5,
            showline=True,
            linecolor="black",
            tickformat=".2%",
        ),
    )
    fig.show()
