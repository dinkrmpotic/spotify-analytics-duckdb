# Spotify Music Trends Analysis

An interactive data analysis project exploring audio features and trends in Spotify's music catalog using DuckDB for SQL analytics and Altair for visualizations.

## Overview

This project analyzes a dataset of Spotify tracks to uncover insights about:
- Most popular tracks and artists
- Audio feature distributions (danceability, energy, tempo, etc.)
- Correlations between audio features and popularity
- Content patterns (explicit vs clean, duration analysis)
- Musical key and genre distributions

## Tech Stack

- **[UV](https://github.com/astral-sh/uv)** - Fast Python package manager
- **DuckDB** - In-process analytical database for fast SQL queries
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations and correlation analysis
- **Altair** - Declarative statistical visualization
- **Jupyter** - Interactive notebook environment

## Dataset

This project uses the [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset) from Kaggle.

### Download Instructions

1. Go to [Kaggle Dataset Page](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset)
2. Download `dataset.csv`
3. Create a `data` folder in the project root (if not exists)
4. Rename the file to `spotify_tracks.csv` and place it in the `data` folder

## Project Structure

```
spotify-analytics/
├── data/
│   └── spotify_tracks.csv
├── src/
│   └── analysis.ipynb
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation

### Prerequisites
- Python 3.10+
- [UV](https://github.com/astral-sh/uv) package manager

### Install UV (if not installed)

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Setup Project

```bash
# Clone/navigate to project directory
cd spotify-analytics

# Install dependencies with UV
uv sync

# Start Jupyter
uv run jupyter notebook
```

## Usage

1. Open `src/analysis.ipynb` in Jupyter
2. Run all cells to see the analysis and visualizations
3. Explore interactive Altair charts

## Analysis Features

| Analysis | Description |
|----------|-------------|
| **Dataset Overview** | Total tracks, artists, albums, and genres |
| **Top Tracks** | Most popular tracks by popularity score |
| **Top Artists** | Artists ranked by average track popularity |
| **Audio Features** | Average danceability, energy, valence, etc. |
| **Correlation Analysis** | How audio features relate to popularity |
| **Tempo Categories** | Track distribution by BPM ranges |
| **Explicit Content** | Comparison of explicit vs clean tracks |
| **Duration Analysis** | Popularity patterns by track length |
| **Key Distribution** | Musical key frequency and popularity |
| **Genre Analysis** | Top genres by track count |

## Visualizations

The notebook includes interactive Altair visualizations:
- Bar charts for top tracks, artists, and genres
- Correlation charts showing feature relationships
- Donut chart for content type distribution
- Histogram for popularity distribution
- Scatter plot for danceability vs energy

## Authors
**Din Krmpotić**

## License

MIT License
