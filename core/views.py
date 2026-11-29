from django.contrib import messages
from django.shortcuts import redirect, render, get_object_or_404
from django.db import OperationalError

from core.forms import BookForm
from core.models import Book

def home(request):
    try:
        books = Book.objects.all()
        return render(request, 'home.html', {'books': books})
    except OperationalError:
        return render(request, '500.html', status=500)


def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book registered successfully.')
            return redirect('book_create')
    else:
        form = BookForm()

    return render(request, 'core/book_form.html', {'form': form})


def book_edit(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully.')
            return redirect('home')
    else:
        form = BookForm(instance=book)
    return render(request, 'book_edit.html', {'form': form})
