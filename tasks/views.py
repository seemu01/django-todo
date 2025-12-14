# near top of file
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Q

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # log user in after signup
            return redirect('tasks:index')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})




# tasks/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Todo
from .forms import TodoForm
from django.core.paginator import Paginator



def welcome(request):
    return render(request, "registration/welcome.html")


def index(request):
    """
    List todos for the current user. If anonymous, show empty list and a call to action.
    Supports simple query parameters: ?q=searchtext and ?ordering=field
    """
    if request.user.is_authenticated:
        qs = Todo.objects.filter(user=request.user).select_related('user').prefetch_related('tags')
    else:
        qs = Todo.objects.none()

    q = request.GET.get('q')
    if q:
        # simple search across title and description
        qs = qs.filter(Q(title__icontains=q) | Q(description__icontains=q))

    ordering = request.GET.get('ordering', '-created_at')
    qs = qs.order_by(ordering)

    paginator = Paginator(qs, 10)  # 10 items per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'tasks/index.html', {'page_obj': page_obj, 'q': q})

@login_required
def create_todo(request):
    """
    Create a new todo tied to request.user.
    """
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save(user=request.user)  # our form handles user and tags
            return redirect('tasks:index')
    else:
        form = TodoForm()
    return render(request, 'tasks/create.html', {'form': form})

@login_required
def detail(request, pk):
    """
    Show one todo details. Only owner can view.
    """
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    return render(request, 'tasks/detail.html', {'todo': todo})

@login_required
def edit_todo(request, pk):
    """
    Edit an existing todo. Only owner can edit.
    """
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save(user=request.user)
            return redirect('tasks:detail', pk=todo.pk)
    else:
        form = TodoForm(instance=todo)
    return render(request, 'tasks/edit.html', {'form': form, 'todo': todo})

@login_required
def delete_todo(request, pk):
    """
    Confirm and delete a todo.
    """
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    if request.method == 'POST':
        todo.delete()
        return redirect('tasks:index')
    return render(request, 'tasks/delete.html', {'todo': todo})


