from django.shortcuts import render,redirect
from .models import Blog, RestaurantMenu, User,Food
from django.views.decorators.cache import cache_control
from django.core.paginator import Paginator

def login(request):
    user = request.session['user_id'] if 'user_id' in request.session else None
    if user:
        return redirect('index')
    
    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        user = User.objects.filter(email=email, password=password)

        if user.exists():

            request.session['user_id'] = user[0].id

            # Login pachi header page open
            # return redirect('header')
            return redirect('index')

        else:
            return render(request, 'login.html', {'error': "Invalid Email or Password"})

    return render(request, 'login.html')
    

def register(request):
      
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # check email already exists
        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {"error": "Email already registered"})

        User.objects.create(
            name=name,
            email=email,
            password=password
        )

        return redirect('login')  

    return render(request, 'register.html')
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def index(request):

    if 'user_id' not in request.session:
        return redirect('login')

    return render(request,'index.html')


def header(request):
    return render(request, 'header.html')

def footer(request):
    return render(request, 'footer.html')

def menu(request):

    # 🔥 AUTO INSERT (only first time)
    if Food.objects.count() == 0:
        data = [
            {"name":"Pizza","price":299,"description":"Cheesy delight","image":"https://images.unsplash.com/photo-1565299624946-b28f40a0ae38"},
            {"name":"Burger","price":199,"description":"Juicy burger","image":"https://images.unsplash.com/photo-1550547660-d9450f859349"},
            {"name":"Pasta","price":249,"description":"Creamy pasta","image":"https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=500"},
            {"name":"Sandwich","price":149,"description":"Grilled sandwich","image":"https://images.unsplash.com/photo-1528735602780-2552fd46c7af"},
            {"name":"Salad","price":129,"description":"Healthy salad","image":"https://images.unsplash.com/photo-1540189549336-e6e99c3679fe"},
            {"name":"Dessert","price":179,"description":"Sweet dessert","image":"https://images.unsplash.com/photo-1551024601-bec78aea704b"},
            {"name":"Fries","price":99,"description":"Crispy fries","image":"https://images.unsplash.com/photo-1541592106381-b31e9677c0e5"},
            {"name":"Noodles","price":199,"description":"Spicy noodles","image":"https://images.unsplash.com/photo-1589302168068-964664d93dc0"},
            {"name":"Ice Cream","price":120,"description":"Cold ice cream","image":"https://images.unsplash.com/photo-1497034825429-c343d7c6a68f"},
        ]

        for i in data:
            Food.objects.create(**i)

    food_list = Food.objects.all()

    paginator = Paginator(food_list, 3)
    page_number = request.GET.get('page')
    foods = paginator.get_page(page_number)

    return render(request, 'menu.html', {'foods': foods})
def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def blog(request):
    return render(request, 'blog.html')


def logout(request):

    if 'user_id' in request.session:
        del request.session['user_id']
        response = redirect('login')

    # prevent browser cache
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'

    return response




def blogdata(request):
    open_post = request.GET.get('open')

    posts = [
        {
            'id': '1',
            'title': 'The Glossary Of Telescopes',
            'image': 'https://restaurantindia.s3.ap-south-1.amazonaws.com/s3fs-public/2023-08/Food%20Tech.jpg',
            'short': 'MCSE boot camps have its supporters and its detractors...',
            'full': 'MCSE boot camps have its supporters and its detractors. Some people do not understand why you should have to spend money on boot camp when you can get the same training online.'
        }
    ]

    return render(request, 'blog.html', {
        'posts': posts,
        'open_post': open_post
    })

    