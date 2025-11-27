import json

class DataManager:
    def __init__(self, path = 'session02/data.json'):
        self.path = path
        
    def read_file(self):
        with open(self.path, 'r') as f:
            return json.load(f)

     
    def write_file(self, data):
        with open(self.path, 'w') as f:
            json.dump(data, f)
        