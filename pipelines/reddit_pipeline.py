from pathlib import Path
import logging
import pandas as pd

from etls.reddit_etl import (
    connect_reddit,
    extract_posts,
    transform_data,
    load_data_to_csv,
)
from utils.constants import CLIENT_ID, SECRET  # add OUTPUT_DIR here if you have it

def reddit_pipeline(
    file_name: str,
    subreddit: str,
    time_filter: str = "day",
    limit: int = 50,
    output_dir: str = "/opt/airflow/data",   # change if you keep paths elsewhere
):
    # 1) connect
    reddit = connect_reddit(CLIENT_ID, SECRET, "Airscholar Agent")

    # 2) extract (use function args, not hardcoded)
    posts = extract_posts(reddit, subreddit=subreddit, time_filter=time_filter, limit=limit)

    if not posts:
        logging.info("No posts returned; skipping transform/load.")
        return []

    # 3) to DataFrame (correct class name)
    df = pd.DataFrame(posts)

    # 4) make sure columns exist before transform to avoid KeyError
    for col in ("created_utc", "over_18", "author"):
        if col not in df.columns:
            df[col] = None

    # 5) transform
    df = transform_data(df)

    # 6) build output path from args (avoid undefined OUTPUT_PATH)
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    output_path = str(Path(output_dir) / f"{file_name}.csv")

    # 7) load
    load_data_to_csv(df, output_path)
    logging.info("Saved %d rows to %s", len(df), output_path)

    return output_path
