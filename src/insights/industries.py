from src.insights.jobs import ProcessJobs


class ProcessIndustries(ProcessJobs):
    def __init__(self):
        super().__init__()

    def get_unique_industries(self) -> set[str]:
        industries = set()
        for job in self.jobs_list:
            industries.add(job["industry"])
        return industries
