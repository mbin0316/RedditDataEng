# run_reddit.py
import argparse
import os
from pipelines.reddit_pipeline import reddit_pipeline

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subreddit", required=True)
    ap.add_argument("--time", default="day")
    ap.add_argument("--limit", type=int, default=200)
    ap.add_argument("--outdir", default="./data")
    args = ap.parse_args()

    # Make sure the output directory exists
    os.makedirs(args.outdir, exist_ok=True)

    # Build file name dynamically (exclude extension, since pipeline adds .csv)
    file_name = f"{args.subreddit}_{args.time}_{args.limit}"

    # Call your ETL correctly
    csv_path = reddit_pipeline(
        file_name=file_name,
        subreddit=args.subreddit,
        time_filter=args.time,
        limit=args.limit,
        output_dir=args.outdir
    )

    # Print the final path for n8n
    print(f"OUTPUT_PATH={csv_path}")

if __name__ == "__main__":
    main()
