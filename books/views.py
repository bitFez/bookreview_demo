from django.shortcuts import render

from .models import Book
# Create your views here.
def home(request):
    books = Book.objects.all()

    context = {'books':books}
    return render(request, 'books/home.html', context)

def book_detail(request, id):
    book = Book.objects.filter(id=id).first()
    context = {"book":book}
    return render(request, 'books/book_detail.html', context)