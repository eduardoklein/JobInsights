from typing import List, Dict
import csv


class ProcessJobs:
    def __init__(self) -> None:
        self.jobs_list = list()

    def read(self, path) -> List[Dict]:
        with open(path, encoding="utf-8") as jobs_csv:
            result = csv.DictReader(jobs_csv, delimiter=",")
            self.jobs_list = list(result)
        return self.jobs_list

    def get_unique_job_types(self) -> set[str]:
        types_of_job = set()
        for job in self.jobs_list:
            types_of_job.add(job["job_type"])
        return types_of_job

    def filter_by_multiple_criteria(
        self, jobs_list, filter_criteria
    ) -> List[dict]:
        if not isinstance(filter_criteria, dict):
            raise TypeError("filter_criteria deve ser um dicionário.")

        filtered_jobs = list()
        for job in self.jobs_list:
            if all(
                job.get(key) == value for key, value in filter_criteria.items()
            ):
                filtered_jobs.append(job)
        return filtered_jobs
