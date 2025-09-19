from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from .forms import RegisterForm, BookForm
from .models import *

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            auth_login(request, user)
            request.session['id'] = user.id
            return redirect('profile')
        else:
            context = "Invalid username or password"
            return render(request, 'login.html', {'context': context})
    return render(request, 'login.html')

def logout(request):
    auth_logout(request)
    request.session.flush()
    return redirect('login')

def profile(request):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    return render(request, 'profile.html', {'user': user})

class BookCreateView(CreateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        user_id = self.request.session.get('id')
        form.instance.author_id = user_id
        return super().form_valid(form)

class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'

class MyBooksView(ListView):
    model = Book
    template_name = 'my_books.html'
    context_object_name = 'books'

    def get_queryset(self):
        user_id = self.request.session.get('id')
        return Book.objects.filter(author_id=user_id)

class BookDetailView(DetailView):
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book'

class BookUpdateView(UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

    def get_queryset(self):
        user_id = self.request.session.get('id')
        return Book.objects.filter(author_id=user_id)

class BookDeleteView(DeleteView):
    model = Book
    success_url = reverse_lazy('book_list')

    def get_queryset(self):
        user_id = self.request.session.get('id')
        return Book.objects.filter(author_id=user_id)