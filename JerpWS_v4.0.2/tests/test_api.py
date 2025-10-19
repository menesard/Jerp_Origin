import unittest
import json
import sys
import os
from werkzeug.security import generate_password_hash

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.database import User

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.client = self.app.test_client()
        db.create_all()

        # Add a test user
        test_user = User(
            username='testuser',
            password_hash=generate_password_hash('testpassword'),
            role='admin',
            is_admin=True
        )
        db.session.add(test_user)
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_login_sets_cookie(self):
        response = self.client.post('/api/login', data=json.dumps(dict(
            username='testuser',
            password='testpassword'
        )), content_type='application/json')

        self.assertEqual(response.status_code, 200)
        self.assertIn('Set-Cookie', response.headers)
        self.assertIn('jwt_token', response.headers['Set-Cookie'])

if __name__ == '__main__':
    unittest.main()