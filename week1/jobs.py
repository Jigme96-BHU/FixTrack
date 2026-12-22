class Job:
    def __init__(self, title, room):
        self.title = title
        self.room = room
        self.status = "Open"

    def mark_done(self):
        self.status = "Done"


job_1 = Job("Fixing the chair", "115")
job_2 = Job("Fix the toilet", "98")

job_2.mark_done()

jobs = []

jobs.append(job_1)
jobs.append(job_2)

for job in jobs:
    print(job.title, job.room, job.status)