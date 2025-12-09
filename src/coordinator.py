from typing import List

from src.types import Job, Report
from src.factory import Factory

class Coordinator():
    def __init__(self, config):
        self.job_queue: List[Job] =  config["job_queue"]
       pass

    def process_queue(self):
        for job in self.job_queue:
            machine_configuration = job["machine"]
            job_order, machine = Factory
