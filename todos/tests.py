from django.contrib.auth.models import User
from django.test import Client, TestCase

from todos.models import ApiToken, Todo


class AuthTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create(username="alice")
        ApiToken.objects.create(user=self.alice, key="alice-key")
        self.client = Client()

    def test_missing_token_is_rejected(self):
        res = self.client.get("/api/todos/")
        self.assertEqual(res.status_code, 401)

    def test_invalid_token_is_rejected(self):
        res = self.client.get(
            "/api/todos/", headers={"Authorization": "Token nope"}
        )
        self.assertEqual(res.status_code, 401)


class TodoApiTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create(username="alice")
        ApiToken.objects.create(user=self.alice, key="alice-key")
        self.headers = {"Authorization": "Token alice-key"}
        self.client = Client()

    def test_list_returns_only_owner_todos(self):
        Todo.objects.create(owner=self.alice, title="mine", position=1)
        other = User.objects.create(username="carol")
        Todo.objects.create(owner=other, title="hers", position=1)
        res = self.client.get("/api/todos/", headers=self.headers)
        titles = [t["title"] for t in res.json()]
        self.assertEqual(titles, ["mine"])

    def test_create_todo(self):
        res = self.client.post(
            "/api/todos/",
            data={"title": "buy milk"},
            content_type="application/json",
            headers=self.headers,
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.json()["title"], "buy milk")

    def test_toggle_completed(self):
        todo = Todo.objects.create(owner=self.alice, title="x", position=1)
        res = self.client.patch(
            f"/api/todos/{todo.id}/",
            data={"completed": True},
            content_type="application/json",
            headers=self.headers,
        )
        self.assertTrue(res.json()["completed"])

    def test_delete_todo(self):
        todo = Todo.objects.create(owner=self.alice, title="x", position=1)
        res = self.client.delete(f"/api/todos/{todo.id}/", headers=self.headers)
        self.assertEqual(res.status_code, 204)
        self.assertFalse(Todo.objects.filter(id=todo.id).exists())
