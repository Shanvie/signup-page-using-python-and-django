from django.shortcuts import render
from django.http import HttpResponse
from .forms import SignUPForm

# Create your views here.
def signup_action(req):
    if req.method =="POST":
        from = SignUPForm(req.POST)
    if form.is_vaild():
        form.save()
        return redirect('login')
    else:
        return HttpResponse('Failed to save the data!')
    else:
        form = SignUPForm()
    return render(req,"signup/signup.html",{'form': form})
