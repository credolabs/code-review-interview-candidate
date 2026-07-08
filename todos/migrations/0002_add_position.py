from django.db import migrations, models, transaction


def set_initial_positions(apps, schema_editor):
    Todo = apps.get_model("todos", "Todo")
    with transaction.atomic():
        todos = list(Todo.objects.order_by("owner_id", "created_at", "id"))
        current_owner = None
        position = 0
        for todo in todos:
            if todo.owner_id != current_owner:
                current_owner = todo.owner_id
                position = 1
            else:
                position += 1
            todo.position = position
        if todos:
            Todo.objects.bulk_update(todos, ["position"])


class Migration(migrations.Migration):
    dependencies = [("todos", "0001_initial")]

    operations = [
        migrations.AddField(
            model_name="todo",
            name="position",
            field=models.IntegerField(default=0),
        ),
        migrations.RunPython(set_initial_positions, migrations.RunPython.noop),
    ]
