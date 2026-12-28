
import boto3

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

print("Connected to LocalStack S3!")

response = s3.list_buckets()

for bucket in response["Buckets"]:
    print("Bucket:", bucket["Name"])

objects = s3.list_objects_v2(
    Bucket="cloudfile-alert-bucket"
)

for obj in objects.get("Contents", []):
    print("File:", obj["Key"])
