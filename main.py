import duckdb
import pandas as pd
import numpy as np

con = duckdb.connect('spotify.db')

df = pd.read_csv('data/spotify_tracks.csv')
con.execute("CREATE TABLE IF NOT EXISTS tracks AS SELECT * FROM df")

print("=" * 60)
print("SPOTIFY MUSIC TRENDS ANALYSIS")
print("=" * 60)

total_tracks = con.execute("SELECT COUNT(*) FROM tracks").fetchone()[0]
total_artists = con.execute("SELECT COUNT(DISTINCT artists) FROM tracks").fetchone()[0]
total_albums = con.execute("SELECT COUNT(DISTINCT album_name) FROM tracks").fetchone()[0]

print(f"\nDataset Overview")
print(f"   Total Tracks: {total_tracks:,}")
print(f"   Unique Artists: {total_artists:,}")
print(f"   Unique Albums: {total_albums:,}")

print("\n" + "=" * 60)
print("TOP 10 MOST POPULAR TRACKS")
print("=" * 60)

top_tracks = con.execute("""
    SELECT track_name, artists, MAX(popularity) as popularity
    FROM tracks
    WHERE popularity IS NOT NULL
    GROUP BY track_name, artists
    ORDER BY popularity DESC
    LIMIT 10
""").fetchdf()

for i, row in top_tracks.iterrows():
    print(f"{i+1:2}. {row['track_name'][:40]:<40} | {row['artists'][:25]:<25} | Pop: {row['popularity']}")

print("\n" + "=" * 60)
print("TOP 10 ARTISTS BY AVERAGE POPULARITY")
print("=" * 60)

top_artists = con.execute("""
    SELECT 
        artists,
        ROUND(AVG(popularity), 2) as avg_popularity,
        COUNT(*) as track_count
    FROM tracks
    WHERE popularity IS NOT NULL
    GROUP BY artists
    HAVING COUNT(*) >= 5
    ORDER BY avg_popularity DESC
    LIMIT 10
""").fetchdf()

for i, row in top_artists.iterrows():
    print(f"{i+1:2}. {row['artists'][:35]:<35} | Avg Pop: {row['avg_popularity']:<6} | Tracks: {row['track_count']}")

print("\n" + "=" * 60)
print("AUDIO FEATURES ANALYSIS")
print("=" * 60)

features = ['danceability', 'energy', 'speechiness', 'acousticness', 'instrumentalness', 'liveness', 'valence']

feature_stats = con.execute(f"""
    SELECT
        ROUND(AVG(danceability), 3) as danceability,
        ROUND(AVG(energy), 3) as energy,
        ROUND(AVG(speechiness), 3) as speechiness,
        ROUND(AVG(acousticness), 3) as acousticness,
        ROUND(AVG(instrumentalness), 3) as instrumentalness,
        ROUND(AVG(liveness), 3) as liveness,
        ROUND(AVG(valence), 3) as valence
    FROM tracks
""").fetchdf()

print("\nAverage Audio Features Across All Tracks:")
for col in feature_stats.columns:
    val = feature_stats[col].values[0]
    print(f"   {col:<18} {val:.3f}")

print("\n" + "=" * 60)
print("POPULARITY VS AUDIO FEATURES CORRELATION")
print("=" * 60)

correlation_df = con.execute("""
    SELECT popularity, danceability, energy, speechiness, 
           acousticness, instrumentalness, liveness, valence, tempo
    FROM tracks
    WHERE popularity IS NOT NULL
""").fetchdf()

correlations = {}
for feature in features + ['tempo']:
    corr = np.corrcoef(correlation_df['popularity'], correlation_df[feature])[0, 1]
    correlations[feature] = corr

sorted_corr = sorted(correlations.items(), key=lambda x: abs(x[1]), reverse=True)

print("\nCorrelation with Popularity:")
for feature, corr in sorted_corr:
    direction = "+" if corr > 0 else "-"
    print(f"   {feature:<18} {direction}{abs(corr):.4f}")

print("\n" + "=" * 60)
print("TRACKS BY TEMPO CATEGORY")
print("=" * 60)

tempo_analysis = con.execute("""
    SELECT 
        CASE 
            WHEN tempo < 80 THEN 'Slow (< 80 BPM)'
            WHEN tempo >= 80 AND tempo < 120 THEN 'Medium (80-120 BPM)'
            WHEN tempo >= 120 AND tempo < 150 THEN 'Fast (120-150 BPM)'
            ELSE 'Very Fast (150+ BPM)'
        END as tempo_category,
        COUNT(*) as track_count,
        ROUND(AVG(popularity), 2) as avg_popularity,
        ROUND(AVG(danceability), 3) as avg_danceability,
        ROUND(AVG(energy), 3) as avg_energy
    FROM tracks
    WHERE tempo IS NOT NULL
    GROUP BY tempo_category
    ORDER BY 
        CASE tempo_category
            WHEN 'Slow (< 80 BPM)' THEN 1
            WHEN 'Medium (80-120 BPM)' THEN 2
            WHEN 'Fast (120-150 BPM)' THEN 3
            ELSE 4
        END
""").fetchdf()

print(f"\n{'Category':<25} {'Tracks':>10} {'Avg Pop':>10} {'Dance':>10} {'Energy':>10}")
print("-" * 65)
for _, row in tempo_analysis.iterrows():
    print(f"{row['tempo_category']:<25} {row['track_count']:>10,} {row['avg_popularity']:>10} {row['avg_danceability']:>10} {row['avg_energy']:>10}")

print("\n" + "=" * 60)
print("EXPLICIT VS NON-EXPLICIT CONTENT")
print("=" * 60)

explicit_analysis = con.execute("""
    SELECT 
        CASE WHEN explicit THEN 'Explicit' ELSE 'Clean' END as content_type,
        COUNT(*) as track_count,
        ROUND(AVG(popularity), 2) as avg_popularity,
        ROUND(AVG(danceability), 3) as avg_danceability,
        ROUND(AVG(energy), 3) as avg_energy
    FROM tracks
    GROUP BY explicit
""").fetchdf()

print(f"\n{'Type':<15} {'Tracks':>12} {'Avg Pop':>12} {'Dance':>12} {'Energy':>12}")
print("-" * 65)
for _, row in explicit_analysis.iterrows():
    print(f"{row['content_type']:<15} {row['track_count']:>12,} {row['avg_popularity']:>12} {row['avg_danceability']:>12} {row['avg_energy']:>12}")

print("\n" + "=" * 60)
print("TRACK DURATION ANALYSIS")
print("=" * 60)

duration_analysis = con.execute("""
    SELECT 
        CASE 
            WHEN duration_ms < 120000 THEN '< 2 min'
            WHEN duration_ms >= 120000 AND duration_ms < 180000 THEN '2-3 min'
            WHEN duration_ms >= 180000 AND duration_ms < 240000 THEN '3-4 min'
            WHEN duration_ms >= 240000 AND duration_ms < 300000 THEN '4-5 min'
            ELSE '5+ min'
        END as duration_category,
        COUNT(*) as track_count,
        ROUND(AVG(popularity), 2) as avg_popularity
    FROM tracks
    WHERE duration_ms IS NOT NULL
    GROUP BY duration_category
    ORDER BY 
        CASE duration_category
            WHEN '< 2 min' THEN 1
            WHEN '2-3 min' THEN 2
            WHEN '3-4 min' THEN 3
            WHEN '4-5 min' THEN 4
            ELSE 5
        END
""").fetchdf()

print(f"\n{'Duration':<15} {'Tracks':>12} {'Avg Popularity':>15}")
print("-" * 45)
for _, row in duration_analysis.iterrows():
    print(f"{row['duration_category']:<15} {row['track_count']:>12,} {row['avg_popularity']:>15}")

print("\n" + "=" * 60)
print("KEY DISTRIBUTION")
print("=" * 60)

key_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

key_analysis = con.execute("""
    SELECT 
        key as key_num,
        COUNT(*) as track_count,
        ROUND(AVG(popularity), 2) as avg_popularity
    FROM tracks
    WHERE key >= 0
    GROUP BY key
    ORDER BY track_count DESC
""").fetchdf()

key_analysis['key_name'] = key_analysis['key_num'].apply(lambda x: key_names[x] if 0 <= x < 12 else 'Unknown')

print(f"\n{'Key':<8} {'Tracks':>12} {'Avg Popularity':>15}")
print("-" * 38)
for _, row in key_analysis.iterrows():
    print(f"{row['key_name']:<8} {row['track_count']:>12,} {row['avg_popularity']:>15}")

print("\n" + "=" * 60)
print("STATISTICAL SUMMARY")
print("=" * 60)

stats = con.execute("""
    SELECT
        ROUND(AVG(popularity), 2) as mean_popularity,
        ROUND(STDDEV(popularity), 2) as std_popularity,
        MIN(popularity) as min_popularity,
        MAX(popularity) as max_popularity,
        ROUND(AVG(tempo), 2) as mean_tempo,
        ROUND(AVG(duration_ms) / 60000, 2) as mean_duration_min
    FROM tracks
""").fetchdf()

print(f"\nPopularity Stats:")
print(f"   Mean: {stats['mean_popularity'].values[0]}")
print(f"   Std Dev: {stats['std_popularity'].values[0]}")
print(f"   Range: {stats['min_popularity'].values[0]} - {stats['max_popularity'].values[0]}")
print(f"\nAverage Tempo: {stats['mean_tempo'].values[0]} BPM")
print(f"Average Duration: {stats['mean_duration_min'].values[0]} minutes")

con.close()

print("\n" + "=" * 60)
print("Analysis Complete!")
print("=" * 60)
