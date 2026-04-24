import joblib
import json
import io
import os
import boto3
from dotenv import load_dotenv
load_dotenv(override=True)

S3_BUCKET   = os.getenv("S3_BUCKET")
S3_DATA_KEY = "churn/data/telco_churn.csv"
S3_MODEL_PREFIX = "churn/models/"

s3 = boto3.client("s3", region_name=os.getenv("AWS_REGION"))

def upload_data_to_s3(filepath):
    """Upload raw dataset to S3"""

    s3.upload_file(filepath,S3_BUCKET,S3_DATA_KEY)
    print("✅ File uploaded to S3")


def load_data_from_s3():
    """Download raw dataset from S3."""
    
    import pandas as pd
    obj = s3.get_object(Bucket=S3_BUCKET, Key=S3_DATA_KEY)
    df  = pd.read_csv(obj["Body"])
    print(f"✅ Loaded data from S3: {df.shape}")
    return df

def upload_model_to_s3(obj, filename: str):
    """Serialize object with joblib and upload to S3."""

    buffer = io.BytesIO()
    joblib.dump(obj, buffer)   # write to buffer
    buffer.seek(0)

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=S3_MODEL_PREFIX + filename,
        Body=buffer.getvalue())

    print(f"✅ {filename} → s3://{S3_BUCKET}/{S3_MODEL_PREFIX}{filename}")

def download_model_from_s3(filename: str):
    """Download and deserialize a joblib file from S3."""

    response = s3.get_object(
        Bucket=S3_BUCKET,
        Key=S3_MODEL_PREFIX + filename)

    buffer = io.BytesIO(response["Body"].read())
    return joblib.load(buffer)

def upload_json(data: dict, filename: str) -> None:
    """Upload a dict as JSON to S3."""

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=S3_MODEL_PREFIX + filename,
        Body=json.dumps(data, indent=2).encode("utf-8"))

    print(f"✅ {filename} → s3://{S3_BUCKET}/{S3_MODEL_PREFIX}{filename}")

def upload_json(data: dict, filename: str) -> None:
    """Upload a dict as JSON to S3."""
    s3.put_object(
        Bucket=S3_BUCKET, Key=S3_MODEL_PREFIX + filename,
        Body=json.dumps(data, indent=2).encode("utf-8"))
    print(f"✅ {filename} → s3://{S3_BUCKET}/{S3_MODEL_PREFIX}{filename}")

if __name__=="__main__":
    #data_upload_to_s3("C:\\Users\\RAJ PAL\\Desktop\\Projects\\Churn-Prediction\\data\\WA_Fn-UseC_-Telco-Customer-Churn.csv")
    df = load_data_from_s3()
