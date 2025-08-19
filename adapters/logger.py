def log_activity(msg, **kwargs):
    import datetime
    with open('backup.log', 'a') as f:
        f.write(f"{datetime.datetime.now()}:{msg}:{kwargs}\n")
