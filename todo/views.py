from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def task_list_create(request):
    
    if request.method == 'POST' and 'add_task' in request.POST:
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()

   
    tasks = Task.objects.order_by('due_date')
    return render(request, 'task_list.html', {'form': form, 'tasks': tasks})

def task_done(request, pk):
    if request.method == 'POST':
        task = get_object_or_404(Task, pk=pk)
        task.delete()
    return redirect('task_list')
