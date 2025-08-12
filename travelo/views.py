from django.shortcuts import render
from .models import Destination

# Create your views here.


def travelo_home(request):
    dests = Destination.objects.all()  # Fetch all Destination objects from the database

    return render(request, "index.html", {'dests': dests}) 









# dest1 = Destination()
#     dest1.name = "Mumbai"
#     dest1.price = 950 
#     dest1.img = "destination_1.jpg"
#     dest1.desc = "Mumbai is the financial capital of India"
#     dest1.offer = False 


#     dest2 = Destination()
#     dest2.name = "Nigeria"
#     dest2.price = 750
#     dest2.img = "destination_2.jpg"
#     dest2.desc = "Nigeria is the most populous country in Africa"
#     dest2.offer = True


#     dest3 = Destination()
#     dest3.name = "London"
#     dest3.price = 1250
#     dest3.img = "destination_3.jpg"
#     dest3.desc = "London is the capital of England and the United Kingdom"
#     dest3.offer = False

#     dests = [dest1, dest2, dest3]