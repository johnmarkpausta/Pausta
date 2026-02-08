from django.shortcuts import render
from ml_model.utils import search_articles
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

def home_view(request):
    return render(request, "home.html")



@login_required
def home_view(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')  # admin goes here
    return render(request, 'home.html')    # normal user
