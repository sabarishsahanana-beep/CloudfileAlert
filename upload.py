
import boto3

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

bucket_name = "cloudfile-alert-bucket"

# Create a sample file
with open("hello.txt", "w") as file:
    file.write("Hello! I am Saha. My first Python S3 upload!")

# Upload file to S3
s3.upload_file(
    "hello.txt",
    bucket_name,
    "hello.txt"
)

print("File uploaded successfully!")
