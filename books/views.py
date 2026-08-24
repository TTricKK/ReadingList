from django.shortcuts import render
from .models import Item
# Create your views here.

def book_list(request):
    books = Item.objects.all()
    return render(request, 'books/book_list.html', {'books': books})