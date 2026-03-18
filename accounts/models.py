from django.contrib.auth.models import AbstractUser
from jobplatform.utils.json_storage import JsonStorage

class User:
    storage = JsonStorage('users.json')

    @classmethod
    def create_user(cls, data):
        return cls.storage.add_item(data)

    @classmethod
    def get_user(cls, user_id):
        return cls.storage.get_item(user_id)

    @classmethod
    def update_user(cls, user_id, data):
        return cls.storage.update_item(user_id, data) 