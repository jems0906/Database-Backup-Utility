import boto3

def upload_file(filename, credentials):
    s3 = boto3.client('s3',
        aws_access_key_id=credentials['aws_access_key_id'],
        aws_secret_access_key=credentials['aws_secret_access_key']
    )
    bucket = credentials['bucket']
    s3.upload_file(filename, bucket, filename)
