import unittest
from app import app


class FlaskAppTestCase(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b'Hello from Dockerized Flask App with CI Pipeline!',
            response.data
        )

    def test_health(self):
        response = self.client.get('/health')

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data['status'], 'healthy')

        self.assertEqual(
            data['message'],
            'Application is running successfully'
        )


if __name__ == '__main__':
    unittest.main()