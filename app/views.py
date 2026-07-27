from django.shortcuts import render

# Create your views here.
def jprint1(request):
    d={'name':'vishnu','age':10}
    return render(request,'jprint1.html',context=d)
