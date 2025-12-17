from django.contrib.auth.decorators import login_required
from django.contrib.flatpages import views

@login_required
def admin_page(request, url):
    return views.flatpage(request, url)
