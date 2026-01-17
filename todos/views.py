from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Todo


@login_required
def todo_app(request):
    """Vista principal de la aplicación de tareas pendientes"""
    todos = Todo.objects.filter(user=request.user, status="PENDING")
    context = {
        'todos': todos,
        'total_count': todos.count(),
    }    
    return render(request, 'todo_home/todo_list.html', context)
