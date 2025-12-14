# tasks/tests.py

from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Todo

User = get_user_model()

class TodoModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alice', password='pass123')

    def test_create_todo(self):
        t = Todo.objects.create(user=self.user, title='Test Task', description='desc')
        self.assertEqual(str(t), 'Test Task (Pending)')
        self.assertFalse(t.completed)
