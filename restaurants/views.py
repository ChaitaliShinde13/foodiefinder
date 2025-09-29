from django.shortcuts import render, get_object_or_404
from .models import Restaurant, MenuItem
from django.contrib.auth.decorators import login_required

def home(request):
    q = request.GET.get('q')
    if q:
        restaurants = Restaurant.objects.filter(name__icontains=q) | Restaurant.objects.filter(location__icontains=q)
    else:
        restaurants = Restaurant.objects.all()
    return render(request, 'restaurants/home.html', {'restaurants': restaurants})


def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    menu_items = restaurant.menu_items.all()
    return render(request, 'restaurants/restaurant_detail.html', {'restaurant': restaurant, 'menu_items': menu_items})

@login_required
def owner_dashboard(request):
    restaurants = Restaurant.objects.filter(owner=request.user)
    return render(request, 'restaurants/owner_dashboard.html', {'restaurants': restaurants})



def restaurant_list(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'restaurants/restaurant_list.html', {'restaurants': restaurants})