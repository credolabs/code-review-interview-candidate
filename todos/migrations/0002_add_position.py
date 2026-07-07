from django.db import migrations, models
from django.db.models import Max


def set_initial_positions(apps, schema_editor):
    Todo = apps.get_model("todos", "Todo")
    # Give existing todos an initial order based on creation time,
    # placing each one after the current highest position for its owner.
    for todo in Todo.objects.order_by("owner_id", "created_at"):
        highest = (
            Todo.objects.filter(owner_id=todo.owner_id).aggregate(m=Max("position"))["m"]
            or 0
        )
        todo.position = highest + 1
        todo.save(update_fields=["position"])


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
