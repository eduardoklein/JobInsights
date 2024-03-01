from src.insights.jobs import ProcessJobs
from typing import List

"""Commit"""


class ProcessIndustries(ProcessJobs):
    def __init__(self):
        super().__init__()

    def get_unique_industries(self) -> List[str]:
        pass
