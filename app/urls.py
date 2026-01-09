from .import views
from django.urls import path


urlpatterns = [
    path('',views.Login,name='Login'),
    path('register/',views.Register,name='Register'),
    path('home/',views.Home,name='Home'),
    path('product',views.Products,name='Product'),
    path('view/<int:id>/',views.View,name='View'),
    path('iphone/',views.Iphone,name='Iphone'),
    path('samsung/',views.samsung,name='samsung'),
    path('oppo/',views.oppo,name='oppo'),
    path('vivo/',views.vivo,name='vivo'),
    path('mi/',views.mi,name='mi'),
    path('logout/',views.Logout,name='Logout'),
]
