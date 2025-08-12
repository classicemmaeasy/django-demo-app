from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout

# Create your views here.
def register(request):
    if request.method == "POST":
        first_name = request.POST.get('firstName')
        last_name = request.POST.get('lastName')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirmPassword')

        if password != confirm_password:
            print("Passwords do not match")
            return render(request, "register.html", {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            print("Username already exists")
            return render(request, "register.html", {'error': 'Username already exists'})  

        if User.objects.filter(email=email).exists():
            print("Email already exists")
            return render(request, "register.html", {'error': 'Email already exists'})    

        user = User.objects.create_user(first_name=first_name, last_name=last_name,username=username,email=email, password=password) 
        
        user.save();
        print("User created successfully")

        return redirect('login')  # Redirect to login page after successful registration

    else:
        return render(request, "register.html")


def login(request):
       if request.method == "POST":
            username = request.POST.get('username')
            password = request.POST.get('password')
           
            user = auth.authenticate(username=username, password=password)

            if user != None:
                auth.login(request, user)
                return redirect("/")  # Redirect to home page after successful login
            else:
                return render(request, 'login.html', {'error': 'Invalid credentials'})
                # return redirect("login")  
       else:
           return render(request, "login.html")
           
def logout(request):
    auth.logout(request)
    return redirect("/")  # Redirect to home page after logout