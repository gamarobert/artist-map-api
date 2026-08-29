class FakeStorage:
    def __init__(self):
        self.uploaded = []

    def from_(self, bucket):
        self.bucket = bucket
        return self

    def upload(self, path, file, file_options):
        self.uploaded.append({"path": path, "size": len(file)})
        return {"path": path}


@pytest.fixture
def storage():
    fake = FakeStorage()
    fake.storage = fake
    return fake
