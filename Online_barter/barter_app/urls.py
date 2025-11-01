"""
URL configuration for my project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .import views


urlpatterns = [
    path('', views.index,name="index"),
    path('index/', views.index,name="index"),
    path("user_login/",views.user_login,name="user_login"),
    path("user_registration/",views.user_registration,name="user_registration"),
    path("login_action/",views.login_action,name="login_action"),
    path("user_action/",views.user_action,name="user_action"),
    path("about/",views.about,name="about"),

    #-----Admin-----
    path("admin_home/",views.admin_home,name="admin_home"),
    path("add_category/",views.add_category,name="add_category"),
    path("remove_category/",views.remove_category,name="remove_category"),
    path('view_feedback/', views.view_feedback, name='view_feedback'),
    path('reply/', views.reply, name='reply'),
    path('barter/', views.barter, name='barter'),
    path('user_list/', views.user_list, name='user_list'),
    path("admin_logout/",views.admin_logout,name="admin_logout"),






#-----user-----
    path("user_home/",views.user_home,name="user_home"),
    path("profile/",views.profile,name="profile"),
    path("add_item/",views.add_item,name="add_item"),
    path("my_item/",views.my_item,name="my_item"),
    path("remove_item/",views.remove_item,name="remove_item"),
    path("item_list/",views.item_list,name="item_list"),
    path("buy_item/",views.buy_item,name="buy_item"),
    path("product_request/",views.product_request,name="product_request"),
    path("approve_request/",views.approve_request,name="approve_request"),
    path("product_history/",views.product_history,name="product_history"),
    path("purchase_history/",views.purchase_history,name="purchase_history"),
      path("feedback/",views.feedback,name="feedback"),
    path("user_logout/",views.user_logout,name="user_logout"),
    path("cancel/",views.cancel,name="cancel"),

]