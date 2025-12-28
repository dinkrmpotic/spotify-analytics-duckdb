# Spotify Music Trends Analysis

A data analysis project that explores audio features and trends in Spotify's music catalog using DuckDB for efficient SQL-based analytics.

## Overview

This project analyzes a dataset of Spotify tracks to uncover insights about:
- Most popular tracks and artists
- Audio feature distributions (danceability, energy, tempo, etc.)
- Correlations between audio features and popularity
- Content patterns (explicit vs clean, duration analysis)
- Musical key distributions

## Tech Stack

- **DuckDB** - In-process analytical database for fast SQL queries
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations and correlation analysis

## Dataset

This project uses the [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset) from Kaggle.

### Download Instructions

1. Go to [Kaggle Dataset Page](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset)
2. Download `dataset.csv`
3. Create a `data` folder in the project root
4. Rename the file to `spotify_tracks.csv` and place it in the `data` folder

```
project/
├── data/
│   └── spotify_tracks.csv
├── main.py
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Analysis Features

| Analysis | Description |
|----------|-------------|
| **Dataset Overview** | Total tracks, artists, and albums |
| **Top Tracks** | Most popular tracks by popularity score |
| **Top Artists** | Artists ranked by average track popularity |
| **Audio Features** | Average danceability, energy, valence, etc. |
| **Correlation Analysis** | How audio features relate to popularity |
| **Tempo Categories** | Track distribution by BPM ranges |
| **Explicit Content** | Comparison of explicit vs clean tracks |
| **Duration Analysis** | Popularity patterns by track length |
| **Key Distribution** | Musical key frequency and popularity |

## Sample Output

```
============================================================
TOP 10 MOST POPULAR TRACKS
============================================================
 1. Track Name                              | Artist                    | Pop: 100
 2. Track Name                              | Artist                    | Pop: 99
...

============================================================
AUDIO FEATURES ANALYSIS
============================================================
Average Audio Features Across All Tracks:
   danceability       0.567
   energy             0.489
   valence            0.402
```

## Key Insights

The analysis reveals patterns such as:
- Which audio features correlate most strongly with popularity
- Optimal track duration for maximum popularity
- How tempo affects danceability and energy
- Distribution of musical keys across the catalog

## Authors
**Din Krmpotić**

## License

MIT License
