from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import firstModel,Picture
from .forms import firstForm,pictureForm

def firstApp(request):
    context = {
        'firstModel': firstModel.objects.all()
    }
    return render(request,'model_all.html',context)

def model_detail(request,pk):
    context = {
        'people': firstModel.objects.get(id=pk)
    }
    return render(request,'model_detail.html',context)

def model_create(request):
    form = firstForm(request.POST or None)
    if form.is_valid(): 
       form.save()
       return redirect('/')
    context={
        'form':form
    }
    return render(request,'model_creat.html',context)

def model_update(request,pk):
    people= firstModel.objects.get(id=pk)
    form = firstForm(request.POST or None,instance=people)
    if form.is_valid():
        form.save()
        return redirect('/')
    context={
        'form':form
    }
    return render(request,'model_update.html',context)

def model_delete(request,pk):
    people= firstModel.objects.get(id=pk)
    people.delete()
    return redirect('/')

def picture_create(request):
    form = pictureForm(request.POST or None,request.FILES or None)
    if form.is_valid(): 
       form.save()
       return redirect('/')
    context={
        'form':form
    }
    return render(request,'picture_create.html',context)

def picture_all(request):
    context = {
        'Picture': Picture.objects.all()
    }
    return render(request,'picture_all.html',context)

