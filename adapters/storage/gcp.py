from google.cloud import storage

def upload_file(filename, credentials):
    client = storage.Client.from_service_account_json(credentials['service_account_json'])
    bucket = client.bucket(credentials['bucket'])
    blob = bucket.blob(filename)
    blob.upload_from_filename(filename)
