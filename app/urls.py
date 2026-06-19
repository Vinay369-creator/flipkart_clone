from django.urls import path,re_path
from .views import *
from django.views.generic import TemplateView

app_name='app'

urlpatterns=[
 path('',index,name='index'), 
 path('cart/',cart,name='cart'),
 path('signup/',signupform.as_view(template_name='signup.html'),name='signup'),
 path('payment/',payment,name='payment'),
 path('userlogin/',userlogin,name='userlogin'),
 path('profile/',profile.as_view(),name='profilee'),
 path('passwordupdate/',passwordupdate,name='passwordupdate'),
 path('userlogout/',userlogout,name='userlogout'),
 path('forgotpassword/',forgotpassword,name='forgotpassword'),
 path('disprod/<str:ptitle>',product,name='disprod'),
 path('addcart/<str:title>',addcart,name='addcart'),
 path('cardremove/<str:title>',cardremove,name='cardremove'),

 path('search/<str:ch>',search_item,name='search'),


# path('cho/',cho,name='cho'),
# path('productcsv/',productcsv,name='productcsv'),
path('useraddressform/',useraddressform,name='useraddressform'),
path('useradd/',useradderssdisplay,name='useradderssdisplay'),

path('change_address/',change_add_address,name='change_add_address'),
path('change_address/<pk>',change_add_address,name='change_add_address'),


path('address_user_book/<pk>/',address_user_book,name='address_user_book'),
path('address_user_book/<pk>/<prodpk>/',address_user_book,name='address_user_book'),

re_path('updateuseraddress/(?P<pk>\d+)/',updateuseraddress.as_view(),name='updateuseraddress'),

]