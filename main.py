"""
Entry point for the Restaurant Tips Analysis project.

Run with:
    python main.py

Uses config/config.yaml for paths and settings.
"""

from src.pipeline import run_pipeline
from src.utils.config import load_config


def main():
    config = load_config()
    output = run_pipeline(config)

    df = output["df"]
    print("Shape:", df.shape)
    print(df.head())
    print("\nSummary statistics:")
    print(df.describe())

    print(f"\nSaved map to {output['map_path']}")
    print(
        "\nNote: run the notebook (notebooks/restaurant_tips_analysis.ipynb) "
        "to see all charts, including the interactive Plotly scatter plot."
    )


if __name__ == "__main__":
    main()
