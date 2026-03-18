from jobplatform.utils.json_storage import JsonStorage

class Job:
    storage = JsonStorage('jobs.json')

    @classmethod
    def create_job(cls, data):
        return cls.storage.add_item(data)

    @classmethod
    def get_job(cls, job_id):
        return cls.storage.get_item(job_id)

    @classmethod
    def get_all_jobs(cls):
        return cls.storage.read_all()

class Rating:
    storage = JsonStorage('ratings.json')

    @classmethod
    def create_rating(cls, data):
        return cls.storage.add_item(data)

    @classmethod
    def get_rating(cls, rating_id):
        return cls.storage.get_item(rating_id)

    @classmethod
    def get_all_ratings(cls):
        return cls.storage.read_all()

    @classmethod
    def get_job_ratings(cls, job_id):
        all_ratings = cls.get_all_ratings()
        return [rating for rating in all_ratings if rating['job_id'] == job_id]

AUTH_USER_MODEL = 'accounts.User' 