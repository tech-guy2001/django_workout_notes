from django.contrib import admin
from django.urls import path,include
from .views import home,about,getdata,postdata,all,search,deletes,updates,add_student,update_student,upload_photo,allphotos,register,user_login,user_logout,addtocards

urlpatterns = [
    path("home",home),
    path("about",about),
    path("getdata",getdata),
    path("postdata",postdata),
    path("",all),
    path("search",search),
    path("delete/<id>",deletes),
    path("updates/<id>",update_student),
    path("add",add_student),
    path("upload_photo",upload_photo),
    path("allphotos",allphotos),
    path("register",register),
    path("login",user_login),
    path("logout",user_logout),
     path("addtocards/<cid>/<pid>",addtocards),
]