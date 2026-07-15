"""
Visualization utilities for the Restaurant Tips Analysis project.
"""

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import seaborn as sns


def plot_bill_vs_tip(df: pd.DataFrame, save_path: str = None) -> None:
    """
    Side-by-side comparison of the total_bill vs. tip relationship:
    a plain Matplotlib scatter plot next to a Seaborn scatter plot colored
    by day of the week.

    Args:
        df (pd.DataFrame): Input dataframe with 'total_bill', 'tip', 'day' columns.
        save_path (str, optional): If provided, save the figure to this path.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    axes[0].scatter(df["total_bill"], df["tip"], alpha=0.6, color="blue")
    axes[0].set_title("Matplotlib: Total Bill vs. Tip", fontsize=12)
    axes[0].set_xlabel("Total Bill")
    axes[0].set_ylabel("Tip")

    sns.scatterplot(x="total_bill", y="tip", hue="day", data=df, ax=axes[1])
    axes[1].set_title("Seaborn: Total Bill vs. Tip (by Day)", fontsize=12)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_bill_by_day(df: pd.DataFrame, kind: str = "box", save_path: str = None) -> None:
    """
    Plot the distribution of total_bill by day of the week.

    Args:
        df (pd.DataFrame): Input dataframe with 'day' and 'total_bill' columns.
        kind (str): Either "box" for a boxplot or "violin" for a violin plot
                    (violin plots additionally show distribution density shape).
        save_path (str, optional): If provided, save the figure to this path.
    """
    plt.figure(figsize=(8, 5))

    if kind == "violin":
        sns.violinplot(data=df, x="day", y="total_bill")
        plt.title("Total Bill by Day (Violin Plot)")
    else:
        sns.boxplot(data=df, x="day", y="total_bill")
        plt.title("Total Bill by Day (Box Plot)")

    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_regression(df: pd.DataFrame, x: str = "total_bill", y: str = "tip", save_path: str = None) -> None:
    """
    Plot a regression plot with a confidence interval band, showing the
    linear relationship (correlation) between two numeric variables.

    Args:
        df (pd.DataFrame): Input dataframe.
        x (str): Column name for the x-axis.
        y (str): Column name for the y-axis.
        save_path (str, optional): If provided, save the figure to this path.
    """
    plt.figure(figsize=(8, 6))
    sns.regplot(data=df, x=x, y=y)
    plt.title(f"Regression Plot: {x} vs {y} (with confidence interval)")
    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_interactive_scatter(df: pd.DataFrame):
    """
    Build an interactive Plotly scatter plot of total_bill vs. tip, colored
    by day, sized by party size, with sex/smoker shown on hover.

    Args:
        df (pd.DataFrame): Input dataframe.

    Returns:
        plotly.graph_objs.Figure: The interactive Plotly figure. Call
                                   `.show()` on it to display, or use it
                                   directly in a notebook cell.
    """
    fig = px.scatter(
        df,
        x="total_bill",
        y="tip",
        color="day",
        size="size",
        title="Interactive Scatter: Total Bill vs. Tip",
        hover_data=["sex", "smoker"],
    )
    return fig
