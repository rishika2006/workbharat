import json
import os
from django.conf import settings

class JsonStorage:
    def __init__(self, filename):
        self.filename = os.path.join(settings.DATA_DIR, filename)
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        if not os.path.exists(self.filename):
            with open(self.filename, 'w') as f:
                json.dump([], f)

    def read_all(self):
        with open(self.filename, 'r') as f:
            return json.load(f)

    def write_all(self, data):
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)

    def add_item(self, item):
        data = self.read_all()
        item['id'] = len(data) + 1
        data.append(item)
        self.write_all(data)
        return item

    def get_item(self, item_id):
        data = self.read_all()
        return next((item for item in data if item['id'] == item_id), None)

    def update_item(self, item_id, updated_data):
        data = self.read_all()
        for item in data:
            if item['id'] == item_id:
                item.update(updated_data)
                self.write_all(data)
                return item
        return None 