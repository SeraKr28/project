# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Code Structure

This is a Python learning and data analysis repository organized into several main areas:

- **`else/`**: Collection of beginner Python scripts covering fundamentals like loops, conditionals, games (hangman, rock-paper-scissors), and basic algorithms
- **`auto/`**: Automation scripts
- **`Data Analysis/`**: Advanced data science and analysis projects including:
  - **`basicData/`**: Streamlit applications for data visualization and analysis
  - **`data clean/`**: Data cleaning utilities with Streamlit UI for CSV processing
  - **`forecstTutorial/`**: Jupyter notebooks for time series forecasting (financial data, cryptocurrency, bakery sales)
  - **`SQL/`**: SQL-related projects

## Environment Setup

The repository uses Python 3.13.1 with virtual environments:
- Main virtual environment: `.venv/` (in repository root)  
- Data Analysis has its own virtual environment: `Data Analysis/venv/`

To activate the main virtual environment:
```bash
source .venv/bin/activate
```

To activate the Data Analysis virtual environment:
```bash
source "Data Analysis/venv/bin/activate"
```

## Key Technologies

- **Data Science Stack**: pandas, numpy, matplotlib, seaborn, scikit-learn
- **Web Applications**: Streamlit for interactive data analysis dashboards
- **Forecasting**: Prophet library for time series analysis (used in forecast tutorials)
- **Notebooks**: Jupyter notebooks for data analysis and experimentation

## Running Applications

### Streamlit Apps
```bash
# Basic data analysis app
streamlit run "Data Analysis/basicData/streamlitt.py"

# Data cleaning utility
streamlit run "Data Analysis/data clean/cleaning.py"
```

### Jupyter Notebooks
```bash
# Navigate to Data Analysis/forecstTutorial/ and run
jupyter notebook
# Or for specific notebooks:
jupyter notebook bakery.ipynb
jupyter notebook btc.ipynb
```

### Individual Scripts
Most scripts in `else/` can be run directly:
```bash
python else/tipcalculator.py
python else/hangman.py
```

## Security Note

The repository contains API keys in `Data Analysis/.streamlit/secrets.toml` - ensure these are not committed to version control and rotate them if exposed.