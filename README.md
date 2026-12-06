# What makes a Steam game succeed?

Over 125,000 games are on Steam, and around 25,000 came out in 2025 alone. Most of them get almost no attention. This project looks at which games break through and what they have in common: genre tags, price, release timing and Early Access.

Dashboard: *(Tableau Public link coming soon)*

## Data
[Steam Games Dataset](https://huggingface.co/datasets/FronkonGames/steam-games-dataset) by FronkonGames on Hugging Face. One row per game, 125,855 games, 40 columns.

The raw file is about 400 MB, so it isn't stored in this repo. `scripts/download_data.py` downloads it.

## Questions
- How fast is the number of new games growing?
- How concentrated is attention? Do a small share of games get most of the reviews?
- Which tags and price points are linked to hits?
- Does Early Access help or hurt?

## Approach
- **Success measure:** total reviews (positive + negative). Owner counts come in very wide ranges, so they can't separate most games.
- **Hit:** 1,000+ reviews and 80%+ positive. 4,972 games (4% of all games) meet this. Note: Thresholds aligned with Steams review score thresholds (source: https://www.steampageanalyzer.com/blog/steam-review-score-thresholds)
- **Cleaning notes:** fixed a broken header in the raw file, rebuilt original prices from sale prices, and found columns where 0 means "no data". Details are in notebook 01.

## Repo structure
```
notebooks/
  01_data_cleaning.ipynb   load, check and clean the raw data
scripts/
  download_data.py         download the raw CSV
data/raw/                  raw and cleaned data (not in git)
images/                    chart exports
requirements.txt           Python packages
```

## How to run
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python scripts\download_data.py
```
Then open the notebooks in order.

## Tools
Python (pandas, numpy, matplotlib, seaborn), Jupyter in VS Code, Git/GitHub, Tableau Public.

## Status
- [x] Data cleaning
- [ ] Analysis
- [ ] Tableau dashboard

## Note on AI use
I used Claude (an AI assistant) as a tutor while learning Python for this project. It explained functions, suggested code, helped debug errors and reviewed my work. I chose the questions and made the final calls on how to clean and analyse the data.
