# Restaurant Tips Analysis 🍽️

Exploring the classic **restaurant tips** dataset to understand how much guests tip, and how that relates to the total bill, day of the week, and party size — using static, statistical, and interactive visualizations.

## Project Overview

- Understanding tip behavior relative to bill size, day, and party size
- Comparing the same relationship across different plotting libraries (Matplotlib, Seaborn, Plotly)
- Statistical visualization with confidence intervals (regression plot)
- Bonus: a standalone interactive map demo using Folium

## Project Structure

```
restaurant-tips-analysis/
├── config/
│   └── config.yaml            # Paths, map coordinates, and output settings
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── restaurant_tips_analysis.ipynb   # Full walkthrough notebook
├── src/
│   ├── data/
│   │   └── load_data.py        # Data loading
│   ├── visualization/
│   │   ├── eda_plots.py        # All chart-plotting functions
│   │   └── maps.py             # Folium map demo
│   ├── utils/
│   │   └── config.py           # Config loader
│   └── pipeline.py             # Chains all steps together
├── reports/
│   └── figures/                # Saved plots + generated map HTML
├── main.py                     # Runs the pipeline end-to-end
├── requirements.txt
└── README.md
```

## Dataset

The tips dataset is loaded directly via `seaborn.load_dataset("tips")` — no download needed. It contains 244 records of restaurant bills with the following columns:

| Column       | Description                                  |
|--------------|-----------------------------------------------|
| total_bill   | Total bill amount (receipt price)             |
| tip          | Tip amount given by the guest                 |
| sex          | Gender of the bill payer                      |
| smoker       | Whether the party included a smoker           |
| day          | Day of the week                               |
| time         | Lunch or Dinner                               |
| size         | Number of people at the table                 |

## Visualizations Covered

- **Scatter plots** (Matplotlib & Seaborn) — total_bill vs. tip
- **Box plot & violin plot** — total_bill distribution by day
- **Regression plot** — total_bill vs. tip with a confidence interval band
- **Interactive scatter plot** (Plotly) — total_bill vs. tip, colored by day, sized by party size
- **Bonus: Folium map** — a standalone interactive map marking Cairo and Alexandria, Egypt

## Getting Started

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the pipeline
```bash
python main.py
```

Or explore the full analysis interactively:
```bash
jupyter notebook notebooks/restaurant_tips_analysis.ipynb
```

## 📈 Key Takeaways

- Tip amount scales roughly with total bill size, showing a fairly strong positive correlation.
- Total bill amounts vary somewhat by day of the week, with weekends generally trending higher.
- Combining static, statistical, and interactive visualizations reveals complementary aspects of the same relationship.

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Plotly (interactive charts)
- Folium (interactive maps)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
