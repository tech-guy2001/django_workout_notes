from django.shortcuts import render,redirect,get_object_or_404 
from demoapp.models import demetable,Photo,addtocard
from demoapp.forms import StudentForm

def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def getdata(request):
    name=request.GET["name"]
    age=request.GET["age"]
    print(name,age)
    d={"name":name,"age":age}
    return render(request,"home.html",d)
def postdata(request):
    if request.method=="POST":
        name=request.POST.get("name")
        age=request.POST.get("age")
        d={"name":name,"age":age}
        demetable.objects.create(name=name,age=age)
        return render(request,"home.html",d) 
    return render(request,"contact.html")  
def all(request):
    a=demetable.objects.all()
    d={"all":a}
    print(a)
    return render(request,"home.html",d)

def search(request):
    name=request.GET["name"]
    a=demetable.objects.filter(name=name).values
    d={"all":a}
    print(a)
    return render(request,"home.html",d)

def deletes(id):
    demetable.objects.filter(id=id).delete()
    return redirect(all)
def updates(request,id):
    ob=demetable.objects.get(id=id)
    if request.method=="POST":
        name=request.POST.get("name")
        age=request.POST.get("age")
        ob.name=name
        ob.age=age
        ob.save()
        return redirect(all)

    return render(request,"contact.html",{"ob":ob})

#forms.py

def add_student(request): 
    if request.method == 'POST': 
        form = StudentForm(request.POST) 
        if form.is_valid(): 
            form.save() 
            return redirect(all) 
    else: 
        form = StudentForm() 
    return render(request, 'add_student.html', {'form': form}) 


def update_student(request, id): 
    student = get_object_or_404(demetable, id=id) 
    if request.method == 'POST': 
        form = StudentForm(request.POST, instance=student) 
        if form.is_valid(): 
            form.save() 
            return redirect(all) 
    else: 
        form = StudentForm(instance=student) 
        return render(request, 'update_student.html', {'form': form})



def upload_photo(request):
    if request.method == 'POST' :
        name=request.POST.get("name")
        price=request.POST.get("price")
        image=request.FILES['image']
        photo = Photo(image=image,name=name,price=price)
        photo.save()
        return render(request, 'upload.html')
    return render(request, 'upload.html')

def allphotos(request):
    a=Photo.objects.all()
    d={"all":a}
    return render(request,"contact.html",d)



from django.contrib.auth.models import User 
from django.contrib.auth import authenticate, login, logout
 
def register(request): 
    if request.method == "POST": 
        username = request.POST['username'] 
        password = request.POST['password'] 
 
        User.objects.create_user( 
            username=username, 
            password=password 
        ) 
 
        return redirect(user_login) 
 
    return render(request, 'register.html')

def user_login(request): 
    if request.method == "POST": 
        username = request.POST['username'] 
        password = request.POST['password'] 
 
        user = authenticate( 
            request, 
            username=username, 
            password=password 
        ) 
 
        if user is not None: 
            login(request, user) 
            return redirect(allphotos) 
 
    return render(request, 'login.html') 

def user_logout(request): 
    logout(request) 
    return redirect(user_login)

def addtocards(request,cid,pid):
    p=Photo.objects.get(id=pid)
    addtocard.objects.create(cid=cid,name=p.name,price=p.price)
    return redirect(allphotos)


def viewcards(request):
    addtocard.objects.filter(cid=User.id)
    


