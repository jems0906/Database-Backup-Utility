import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
import click
import storage.local as local
import storage.s3 as s3
import storage.gcp as gcp
import storage.azure_storage as azure
from adapters import mysql_adapter, postgres, mongo, sqlite
from logger import log_activity
from notifier import send_slack_notification
from scheduler import schedule_backup

@click.group()
def cli():
    pass

@cli.command()
@click.option('--db-type', required=True, type=str)
@click.option('--host', type=str)
@click.option('--port', type=int)
@click.option('--username', type=str)
@click.option('--password', type=str)
@click.option('--database', type=str)
@click.option('--backup-type', default='full', type=str)
@click.option('--storage', default='local', type=str)
@click.option('--cloud-credentials', type=str)
def backup(db_type, host, port, username, password, database, backup_type, storage, cloud_credentials):
    """Backup the database."""
    # Sample Adapter Selection
    adapter = None
    if db_type == 'mysql':
        adapter = mysql_adapter.MySQLAdapter(host, port, username, password, database)
    elif db_type == 'postgres':
        adapter = postgres.PostgresAdapter(host, port, username, password, database)
    elif db_type == 'mongo':
        adapter = mongo.MongoAdapter(host, port, username, password, database)
    elif db_type == 'sqlite':
        adapter = sqlite.SQLiteAdapter(database)
    else:
        click.echo('Unsupported database type')
        return

    if not adapter.test_connection():
        click.echo('Connection failed')
        return

    backup_file = adapter.backup(backup_type)
    compressed_file = local.compress_file(backup_file)

    # Storage logic
    if storage == 'local':
        local.save_file(compressed_file)
    elif storage == 's3':
        s3.upload_file(compressed_file, cloud_credentials)
    elif storage == 'gcp':
        gcp.upload_file(compressed_file, cloud_credentials)
    elif storage == 'azure':
        azure.upload_file(compressed_file, cloud_credentials)
    else:
        click.echo('Unsupported storage option')

    log_activity("Backup completed", db_type=db_type, database=database)
    send_slack_notification(f"Backup completed for {database}")

@cli.command()
@click.option('--db-type', required=True, type=str)
@click.option('--backup-file', required=True, type=str)
@click.option('--host', type=str)
@click.option('--port', type=int)
@click.option('--username', type=str)
@click.option('--password', type=str)
@click.option('--database', type=str)
@click.option('--selective', type=str)
def restore(db_type, backup_file, host, port, username, password, database, selective):
    adapter = None
    if db_type == 'mysql':
        adapter = mysql_adapter.MySQLAdapter(host, port, username, password, database)
    elif db_type == 'postgres':
        adapter = postgres.PostgresAdapter(host, port, username, password, database)
    elif db_type == 'mongo':
        adapter = mongo.MongoAdapter(host, port, username, password, database)
    elif db_type == 'sqlite':
        adapter = sqlite.SQLiteAdapter(database)
    else:
        click.echo('Unsupported database type')
        return

    if not adapter.test_connection():
        click.echo('Connection failed')
        return

    result = adapter.restore(backup_file, selective)
    if result:
        log_activity("Restore completed", db_type=db_type, database=database, selective=selective)
        send_slack_notification(f"Restore completed for {database} (Selective: {selective})" if selective else f"Restore completed for {database}")
        click.echo('Restore completed')
    else:
        click.echo('Restore failed')

@cli.command()
@click.option('--db-type', required=True)
@click.option('--host', type=str)
@click.option('--port', type=int)
@click.option('--username', type=str)
@click.option('--password', type=str)
@click.option('--database', type=str)
def test_connection(db_type, host, port, username, password, database):
    pass

@cli.command()
@click.option('--interval', default='daily')
@click.option('--time', default='02:00')
def schedule(interval, time):
    schedule_backup(interval, time)

if __name__ == "__main__":
    cli()
