from django.shortcuts import render
from django.contrib.auth.decorators import login_required


# @login_required
def todo_app(request):
    return render(request, "layouts/base_todo.html")
