from typing import Union, List, Dict
from src.insights.jobs import ProcessJobs


class ProcessSalaries(ProcessJobs):
    def __init__(self):
        super().__init__()

    def get_max_salary(self) -> int:
        max_salary_value = list()
        for job in self.jobs_list:
            if job["max_salary"].strip().isdigit():
                max_salary_value.append(int(job["max_salary"]))
        return max(max_salary_value)

    def get_min_salary(self) -> int:
        min_salary_value = list()
        for job in self.jobs_list:
            if job["min_salary"].strip().isdigit():
                min_salary_value.append(int(job["min_salary"]))
        return min(min_salary_value)

    def matches_salary_range(self, job: Dict, salary: Union[int, str]) -> bool:
        pass

    def filter_by_salary_range(
        self, jobs: List[dict], salary: Union[str, int]
    ) -> List[Dict]:
        pass
