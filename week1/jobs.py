class Job:
    def __init__(self, title, room):
        self.title = title
        self.room = room
        self.status = "Open"

    def mark_done(self):
        self.status = "Done"


def add_job(jobs, title, room):
    job = Job(title, room)
    jobs.append(job)
    return job


def find_open_jobs(jobs):
    open_jobs = []

    for job in jobs:
        if job.status == "Open":
            open_jobs.append(job)
    return open_jobs


def find_jobs_by_room(jobs, room):
    matches = []

    for job in jobs:
        if job.room == room:
            matches.append(job)
    return matches


jobs = []

add_job(jobs, "Fixing the chair", "115")
toilet_job = add_job(jobs, "Fix the toilet", "98")
add_job(jobs, "New Pendant allocation", "112")

toilet_job.mark_done()

open_jobs = find_open_jobs(jobs)

room_98 = find_jobs_by_room(jobs, "98")

for job in jobs:
    print(job.title, job.room, job.status)

print("=================================")
for job in open_jobs:
    print(job.title, job.room, job.status)

print("=================================")
for job in room_98:
    print(job.title, job.room, job.status)
