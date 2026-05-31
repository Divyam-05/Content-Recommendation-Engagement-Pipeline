import os
import pandas as pd
import random
from datetime import datetime, timedelta

# =====================================================
# CONFIG
# =====================================================
NUM_USERS = 1000
MIN_WATCHES = 50
MAX_WATCHES = 200
DAYS_RANGE = 60

# =====================================================
# SAFE PATH HANDLING (NO RELATIVE PATH ISSUES)
# =====================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

MOVIES_PATH = os.path.join(DATA_DIR, "movies.csv")
OUTPUT_PATH = os.path.join(DATA_DIR, "watch_history.csv")

print("📂 Reading movies from:", MOVIES_PATH)

# =====================================================
# LOAD MOVIE DATA
# =====================================================
movies_df = pd.read_csv(MOVIES_PATH)

# Split genres safely
movies_df["genre_list"] = movies_df["listed_in"].str.split(",").apply(
    lambda x: [g.strip() for g in x] if isinstance(x, list) else []
)

# Collect all unique genres
all_genres = sorted({g for genres in movies_df["genre_list"] for g in genres})

# =====================================================
# HELPER FUNCTION: DATE GENERATION
# =====================================================
def random_watch_date(is_favorite):
    if is_favorite:
        days_ago = random.randint(0, 15)   # recent
    else:
        days_ago = random.randint(0, DAYS_RANGE)
    return (datetime.today() - timedelta(days=days_ago)).date()

# =====================================================
# GENERATE WATCH HISTORY
# =====================================================
watch_logs = []

for user_id in range(1, NUM_USERS + 1):

    favorite_genres = random.sample(all_genres, 2)
    num_watches = random.randint(MIN_WATCHES, MAX_WATCHES)

    for _ in range(num_watches):
        movie = movies_df.sample(1).iloc[0]
        movie_genres = movie["genre_list"]

        is_favorite = any(g in favorite_genres for g in movie_genres)

        completion_pct = (
            random.randint(70, 100) if is_favorite
            else random.randint(10, 100)
        )

        watch_duration_min = random.randint(20, 180)

        watch_logs.append({
            "user_id": user_id,
            "show_id": movie["show_id"],
            "watch_date": random_watch_date(is_favorite),
            "watch_duration_min": watch_duration_min,
            "completion_pct": completion_pct
        })

# =====================================================
# SAVE OUTPUT
# =====================================================
watch_history_df = pd.DataFrame(watch_logs)
watch_history_df.to_csv(OUTPUT_PATH, index=False)

print("✅ watch_history.csv successfully created in data/ folder")
