from azure.storage.blob import BlobServiceClient

def upload_file(filename, credentials):
    connect_str = credentials['connection_string']
    client = BlobServiceClient.from_connection_string(connect_str)
    container = client.get_container_client(credentials['container'])
    with open(filename, "rb") as data:
        container.upload_blob(name=filename, data=data)
