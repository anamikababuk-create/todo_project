from django.shortcuts import render, redirect
from .models import Task

def home(request):

    if request.method == 'POST':
        title = request.POST.get('title')

        if title:
            Task.objects.create(title=title)

        return redirect('/')

    tasks = Task.objects.all()

    return render(request, 'todo/home.html', {'tasks': tasks})


def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()

    return redirect('/')


def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)

    if not task.completed:
        task.delete()

    return redirect('/')