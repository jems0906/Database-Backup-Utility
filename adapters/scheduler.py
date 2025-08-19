from apscheduler.schedulers.background import BackgroundScheduler

def schedule_backup(interval, time):
    scheduler = BackgroundScheduler()
    # Example: schedule job here
    # scheduler.add_job(your_backup_func, 'interval', days=1, start_date='2023-07-01 00:00:00')
    scheduler.start()
