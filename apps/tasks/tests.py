from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Task

class TaskTests(TestCase):
    def test_nouvelle_tache_a_faire(self):
        user = get_user_model().objects.create_user(username="test", password="test-pass")
        task = Task.objects.create(owner=user, title="Écrire la CI")
        self.assertEqual(task.status, Task.Status.TODO)

    def test_healthz(self):
        self.assertEqual(self.client.get("/healthz/").status_code, 200)