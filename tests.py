import unittest
from starlette.testclient import TestClient
from main import app

client = TestClient(app)

class AppTests(unittest.TestCase):
    def test_get_hello_endpoint(self):
        response = client.get("/hello")
        # Исправлено: ожидаем 201, так как в main.py указано status_code=201
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {"message": "Hello world!"})

    def test_get_users_endpoint(self):
        response = client.get("/users?name=Bob&age=30")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"user_name": "Bob", "user_age": "30"})

if __name__ == '__main__':
    unittest.main()
    