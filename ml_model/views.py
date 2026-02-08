from django.shortcuts import render, redirect, get_object_or_404
from ml_model.utils import search_articles
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.contrib.auth.models import User


# SEARCH
def search_view(request):
    query = request.GET.get("q", "")
    page_number = request.GET.get("page", 1)

    results = []
    if query:
        all_results = search_articles(query, top_n=100)
        paginator = Paginator(all_results, 10)
        page_obj = paginator.get_page(page_number)

        return render(request, "search_results.html", {
            "query": query,
            "results": page_obj.object_list,
            "page_obj": page_obj,
            "total_results": paginator.count,
            "current_page": page_obj.number,
            "total_pages": paginator.num_pages,
        })

    return render(request, "search_results.html", {
        "query": query,
        "results": results,
        "page_obj": None,
        "total_results": 0,
        "current_page": 1,
        "total_pages": 1,
    })


# HOME
def home_view(request):
    return render(request, "home.html")


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            # Redirect admin to admin dashboard
            if user.is_staff:
                return redirect("admin_dashboard")
            # Redirect regular user to home
            return redirect("home")

        return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


# REGISTER
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")


# ADMIN CHECK
def is_admin(user):
    return user.is_staff


# ADMIN DASHBOARD
@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    active_users = User.objects.filter(is_active=True).order_by('-last_login')
    archived_users = User.objects.filter(is_active=False)

    return render(request, 'admin.html', {
        'active_users': active_users,
        'archived_users': archived_users
    })



# # DELETE USER
@login_required
@user_passes_test(is_admin)
def archive_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user != request.user:
        user.is_active = False
        user.save()
    return redirect('admin_dashboard')

# ARCHIVE USER
@login_required
@user_passes_test(is_admin)
def archive_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user != request.user:  # prevent archiving self
        user.is_active = False
        user.save()
    return redirect('admin_dashboard')

# RESTORE USER
@login_required
@user_passes_test(is_admin)
def restore_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.is_active = True
    user.save()
    return redirect('admin_dashboard')


