"""
Data loading utilities for the Restaurant Tips Analysis project.

Dataset: the classic "tips" dataset, loaded via seaborn's built-in loader.
"""

import pandas as pd
import seaborn as sns


def load_data() -> pd.DataFrame:
    """
    Load the restaurant tips dataset via seaborn's built-in dataset loader.

    Columns:
        total_bill: Total bill amount (receipt price)
        tip: Tip amount given by the guest (our variable of interest)
        sex: Gender of the bill payer
        smoker: Whether the party included a smoker
        day: Day of the week
        time: Lunch or Dinner
        size: Number of people at the table

    Returns:
        pd.DataFrame: Raw tips dataframe.
    """
    return sns.load_dataset("tips")
