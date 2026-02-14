from django.shortcuts import render

# Create your views here.
#URL -> Functions(view) -> web page
#1.When we visit login page.
#2. When we login by submitting the login form.
def login_action(req):
    if req.method == "POST":
        form = LoginForm(req.POST)
        if form.is_valid():
            u=form.cleaned_data['username']
            p=form.cleaned_data['password']
user = authenticate(req, username=u,password=p)

if user:
    login(req,user)
    return redirect('welcome')
else:
        return redirect('error')
else:
        return HttpResponse('Failed to savethe Data!!')
else:
        form = LoginForm()
        return render(req,"login/login.html",{'form':form})
def logout_action(req):
    logout(req)
    return redirect('login')
def welcome(req):
    return redirect(req,"login/welcome.html")
def error(req):
    return redirect(req,"login/error.html")

