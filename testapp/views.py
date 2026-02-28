from django.shortcuts import render
from testapp.forms import Nameform,Ageform,Gfform

# Create your views here.
def name_view(request):
    form = Nameform()
    return render(request, 'testapp/name.html',{'form':form})

def age_view(request):
    name = request.GET['name']
    request.session['name'] = name
    form = Ageform()
    return render(request,'testapp/age.html',{'name':name,'form':form})


def gf_view(request):
    age = request.GET['age']
    request.session['age'] = age
    name = request.session['name']
    form = Gfform()
    return render(request,'testapp/gf.html',{'form':form,'name':name})
    

def result_view(request):
    gf = request.GET['gf']
    request.session['gf'] = gf
    name = request.session['name']
    age = request.session['age']
    gf = request.session['gf']
    return render(request,'testapp/result.html',{'name':name,'age':age,'gf':gf})