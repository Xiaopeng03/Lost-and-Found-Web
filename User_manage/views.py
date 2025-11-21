from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm

def signin(request):
    return render(request,'signin.html')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('User registered successfully !')
    else:
        form = UserCreationForm()
    return render(request,'signup.html',{'form':form})
