from google.cloud import storage, bigquery
import config

_storage_client = None
_bq_client = None

def get_storage():
    global _storage_client
    if _storage_client is None:
        _storage_client = storage.Client(project=config.PROJECT_ID)
    return _storage_client

def get_bq():
    global _bq_client
    if _bq_client is None:
        _bq_client = bigquery.Client(project=config.PROJECT_ID)
    return _bq_client

def list_policies():
    bucket = get_storage().bucket(config.BUCKET_NAME)
    return [b.name for b in bucket.list_blobs(prefix="data/policies/") if not b.name.endswith("/")]

def read_policy(blob_name: str) -> str:
    if not blob_name.startswith("data/policies/"):
        return "Access denied: Only official policy documents under data/policies/ may be read."
    bucket = get_storage().bucket(config.BUCKET_NAME)
    blob = bucket.blob(blob_name)
    if not blob.exists():
        return f"Policy document not found: {blob_name}"
    return blob.download_as_text()

def get_plan_counts():
    query = f"""
        SELECT plan_tier, COUNT(*) AS employee_count
        FROM `{config.PROJECT_ID}.{config.DATASET_ID}.employees`
        GROUP BY plan_tier
        ORDER BY plan_tier
    """
    rows = get_bq().query(query).result()
    return "\n".join(f"- {r.plan_tier}: {r.employee_count} employees" for r in rows)
