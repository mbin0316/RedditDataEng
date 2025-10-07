import s3fs
from typing import Optional
from utils.constants import AWS_ACCESS_KEY_ID, AWS_ACCESS_KEY

def connect_s3() -> Optional[s3fs.S3FileSystem]:
    try:
        s3 = s3fs.S3FileSystem(
            anon=False,
            key=AWS_ACCESS_KEY_ID,
            secret=AWS_ACCESS_KEY,
        )
        return s3
    except Exception as e:
        print(f"[connect_s3] Failed to connect: {e}")
        return None

def create_bucket(s3: s3fs.S3FileSystem, bucket: str) -> bool:
   
    try:
        bucket = bucket.strip().strip("/")
        if not bucket:
            print("[create_bucket] Bucket name is empty.")
            return False

        if not s3.exists(bucket):
            s3.mkdir(bucket)
            print("Bucket created")
        else:
            print("Bucket already exists")
        return True
    except Exception as e:
        print(f"[create_bucket] Error: {e}")
        return False

def upload_to_s3(
    s3: s3fs.S3FileSystem,
    file_path: str,
    bucket: str,
    s3_file_name: str,
) -> bool:
   
    try:
        bucket = bucket.strip().strip("/")
        s3_file_name = s3_file_name.strip().lstrip("/")

        if not bucket or not s3_file_name:
            print("[upload_to_s3] Bucket or s3_file_name is empty.")
            return False

        raw_prefix = f"{bucket}/raw"
        try:
            s3.makedirs(raw_prefix, exist_ok=True)
        except TypeError:
            if not s3.exists(raw_prefix):
                s3.mkdir(raw_prefix)

        dest = f"{raw_prefix}/{s3_file_name}"
        s3.put(file_path, dest)
        print("File uploaded to s3")
        return True

    except FileNotFoundError:
        print("[upload_to_s3] The local file was not found.")
        return False
    except Exception as e:
        print(f"[upload_to_s3] Error: {e}")
        return False
