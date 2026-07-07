from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from todos.models import ApiToken, Todo

USERS = [
    ("alice", "alice-demo-token", ["Buy milk", "Walk the dog", "Ship the PR"]),
    ("bob", "bob-demo-token", ["Renew passport", "Book dentist"]),
]


class Command(BaseCommand):
    help = "Create demo users and todos for the exercise."

    def handle(self, *args, **options):
        for username, token_key, titles in USERS:
            user, _ = User.objects.get_or_create(username=username)
            ApiToken.objects.get_or_create(user=user, defaults={"key": token_key})
            if user.todos.exists():
                continue
            for index, title in enumerate(titles):
                Todo.objects.create(owner=user, title=title, position=index)
            self.stdout.write(self.style.SUCCESS(f"seeded {username}"))
