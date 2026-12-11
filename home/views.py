from django.shortcuts import render

from django.http import HttpResponse


# Create your views here.

def home(request):
    # return HttpResponse("""<h1>Hey i am a Django Server.<h1>
    #      <p> Hey this is coming from Django Server</p>
    #      <hr>
    #      <h3 style="color:red">  Hope you are loving it!!!""")
    peoples = [
            {'name' : 'Abhijeet Gupta', 'age' : 26},
            {'name' : 'Rohan Sharma', 'age' : 23},
            {'name' : 'Vicky Kaushal', 'age' : 17},
            {'name' : 'Sandeep', 'age' : 63} 
        ]

  
    vegetables = ['Pumpkin', 'Tomato', 'Potato']
    

    return render (request,"index.html", context = {'page' : "Django 2026", 'peoples': peoples, 'vegetables':vegetables})
    
    
def about(request):
    context = {'page' : 'About'}
    return render (request,"about.html", context)

def contact(request):
    context = {'page' : 'Contact'}
    return render (request,"contact.html", context)




def success_page(request):
    print("*" * 10)
    return HttpResponse("<h1>Hey this is a Success page</h1>")