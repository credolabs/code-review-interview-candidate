import json

from django.db.models import Max
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .auth import require_token
from .models import Todo


def _get_todo(pk, user):
    return Todo.objects.get(pk=pk, owner=user)


@csrf_exempt
@require_token
def todos_collection(request):
    if request.method == "GET":
        todos = Todo.objects.filter(owner=request.user).order_by("position")
        return JsonResponse([t.as_dict() for t in todos], safe=False)
    if request.method == "POST":
        data = json.loads(request.body or "{}")
        highest = (
            Todo.objects.filter(owner=request.user).aggregate(m=Max("position"))["m"]
            or 0
        )
        todo = Todo.objects.create(
            owner=request.user,
            title=data.get("title", ""),
            position=highest + 1,
        )
        return JsonResponse(todo.as_dict(), status=201)
    return JsonResponse({"detail": "Method not allowed."}, status=405)


@csrf_exempt
@require_token
def todo_detail(request, pk):
    try:
        todo = _get_todo(pk, request.user)
    except Todo.DoesNotExist:
        return JsonResponse({"detail": "Not found."}, status=404)

    if request.method == "PATCH":
        data = json.loads(request.body or "{}")
        if "title" in data:
            todo.title = data["title"]
        if "completed" in data:
            todo.completed = data["completed"]
        todo.save()
        return JsonResponse(todo.as_dict())
    if request.method == "DELETE":
        todo.delete()
        return HttpResponse(status=204)
    return JsonResponse({"detail": "Method not allowed."}, status=405)


@csrf_exempt
@require_token
def todos_reorder(request):
    if request.method != "POST":
        return JsonResponse({"detail": "Method not allowed."}, status=405)
    data = json.loads(request.body or "{}")
    for index, todo_id in enumerate(data.get("order", [])):
        todo = _get_todo(todo_id, request.user)
        todo.position = index
        todo.save(update_fields=["position"])
    return JsonResponse({"detail": "ok"})
