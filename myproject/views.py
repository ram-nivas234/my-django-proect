from django.http import HttpResponse
from django.shortcuts import render
def home(request):
    # return HttpResponse("Hello this is home page of my project")
    return render(request, 'index.html')

def about(request):
    return HttpResponse("This is all about myproject")

def contact(request):
    return HttpResponse("no contact details yet")