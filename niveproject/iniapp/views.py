from django.shortcuts import render
from django.http import HttpResponse
from.import forms
def yourfunction(request):
    return HttpResponse("happy journey")
def mydemo(request):
    a="victory"
    return render(request,'j.html',{'value':a})
def demo(request):
    z="jesus is coming soon"
    return render(request,'inherit.html',{'values':z})

# Create your views here.
def formshow(request):
    f=forms.myform()
    if request.method=='POST':
        f1=forms.myform(request.POST)
        if f1.is_valid():
            f1.save()
            
    return render(request,'myform.html',{'form':f})