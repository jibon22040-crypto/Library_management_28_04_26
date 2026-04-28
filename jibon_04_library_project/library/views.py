from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import RegisterForm, LoginForm, ProfileForm, CustomPasswordChangeForm
from .models import ProfileModel

from .models import Category, Book
from .forms import CategoryForm, BookForm
from .decorators import superuser_required




def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        ProfileModel.objects.create(user=user)
        return redirect('login')
    return render(request, 'myapp/Auth/register.html', {'form': form})


def login_view(request):
    form = LoginForm(request, data=request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        return redirect('profile')
    return render(request, 'myapp/Auth/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def profile_view(request):
    profile, created = ProfileModel.objects.get_or_create(user=request.user)
    return render(request, 'myapp/Auth/profile.html', {'profile': profile})


@login_required
def edit_profile(request):
    profile, created = ProfileModel.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)

    if form.is_valid():
        form.save()
        return redirect('profile')

    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Edit Profile',
        'submit_btn': 'Update'
    })


@login_required
def change_password_view(request):
    form = CustomPasswordChangeForm(user=request.user, data=request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('login')

    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Change Password',
        'submit_btn': 'Update Password'
    })



# ---------------- CATEGORY CRUD ---------------- #

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category/list.html', {'categories': categories})


@superuser_required
def category_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Category',
        'submit_btn': 'category_create'
        })


@superuser_required
def category_update(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Category',
        'submit_btn': 'category_update'
        })


@superuser_required
def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return redirect('category_list')


# ---------------- BOOK CRUD ---------------- #

@login_required
def book_list(request):
    books = Book.objects.select_related('category')
    return render(request, 'book/list.html', {'books': books})


@superuser_required
def book_create(request):
    form = BookForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Book',
        'submit_btn': 'book_create'
        })


@superuser_required
def book_update(request, id):
    book = get_object_or_404(Book, id=id)
    form = BookForm(request.POST or None, request.FILES or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Book',
        'submit_btn': 'book_update'
        })


@superuser_required
def book_delete(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('book_list')


# ---------------- EXTRA FEATURE ---------------- #

@login_required
def books_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    books = category.books.all()
    return render(request, 'book/by_category.html', {
        'category': category,
        'books': books
    })
    
    
    
def home(request):
    categories = Category.objects.all()
    books = Book.objects.all()

    return render(request, 'home.html', {
        'categories': categories,
        'books': books
    })