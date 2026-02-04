from apscheduler.schedulers.background import BackgroundScheduler
import threading
import time


class ManagerScheduler:
    def __init__(self):
        self.scheduler = BackgroundScheduler()

    def start(self):
        self.scheduler.start()

    def add_interval_job(self, func, minutes=10, id=None):
        self.scheduler.add_job(func, 'interval', minutes=minutes, id=id)

    def shutdown(self):
        self.scheduler.shutdown(wait=False)
