from typing import List, Dict
import csv


class ProcessJobs:
    def __init__(self) -> None:
        self.jobs_list = list()

    def read(self, path: str) -> List[Dict]:
        with open(path, encoding="utf-8") as jobs_csv:
            result = csv.DictReader(jobs_csv, delimiter=",")
            self.jobs_list = list(result)
        return self.jobs_list

    def get_unique_job_types(self) -> List[str]:
        types_of_jobs = set()
        for job in self.jobs_list:
            types_of_jobs.add(job["job_type"])
        return types_of_jobs

    def filter_by_multiple_criteria(self) -> List[dict]:
        pass
