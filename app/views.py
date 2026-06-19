from django.shortcuts import render,redirect 
from django.views.generic import *
from .models import *
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import authenticate,login,logout
from .models import *
from django.core.mail import send_mail
from django.contrib import messages
import random
from decouple import config
from django.http import HttpResponse,HttpResponseRedirect
from django.urls import reverse,reverse_lazy
from .forms import *
from django.db.models import Q


def index(request):
    if request.session.get('mobile'):
        mob=request.session.get('mobile')
        mixname=request.session.get('mixname')
        ch=Choice.objects.all()
        prod1=Product.objects.all()[:4]
        prod2=Product.objects.all()[5:9]
        cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
        if request.method=='POST':
            userval=request.POST.get('value')
            return redirect('app:search',userval)
        d={'mob':mob,'mixname':mixname,'ch':ch,'prod1':prod1,'prod2':prod2,'cart':cart}
        return render(request,'index.html',d)
    return render(request,'index.html')


def userlogin(request):
    if request.method=='POST':
        mobb=request.POST['mob']
        pas=request.POST['pas']
        ao=authenticate(mobile=mobb,password=pas)
        if ao:
            login(request,ao)
            uo=CustomUser.objects.get(mobile=mobb)
            request.session['mobile']=mobb
            request.session['mixname']=uo.firstname[0]+uo.lastname[0]
            return HttpResponseRedirect(reverse('app:index'))
    return render(request,'signin.html')


class signupform(TemplateView):
    def post(self,request):
        fname=request.POST['fname']
        lname=request.POST['lname']
        mob=request.POST['mob']   
        em=request.POST['email']  
        pas1=request.POST['pas1']
        pas2=request.POST['pas2']
        act=request.POST.get('btn')
        if act=='Send OTP':
            ee=CustomUser.objects.filter(mobile=mob)
            if ee:
                 messages.error(request,'mobile already exists')
                 return redirect('app:signup')
            if pas1!=pas2:
                 messages.error(request,'password mis matched')
                 return redirect('app:signup')      
            otp=''
            for _ in range(4):
                otp+=str(random.randint(0,9))
            send_mail('Registration validation',
                      f""" 
                      Hello, 
                      Your one-time passcode for your Netflix account is:
                      {otp}
                      This passcode is valid for 10 minutes.""",
                      config('host_name'),
                      [em],
                      fail_silently=False)
            request.session['otp']=otp           
            d={'fn':fname,'ln':lname,'mo':mob, 'em':em,'pas':pas1,'msg':'otp sent successfully'}
            return render(request,'signup.html',d)
        
        elif act=='Register':
                otp=request.POST['otpp']
                opt=request.session.get('otp')
                print('this is session otp',opt)
                print('this is form  otp',opt)
                if otp!=opt:
                     messages.error(request,'otp missmatched')
                     return render(request,'signup.html')
                else:
                    uo=CustomUser.objects.create(firstname=fname,lastname=lname,email=em,mobile=mob)
                    uo.set_password(pas1)
                    uo.save()
                    messages.success(request,'registration successful')
                    return redirect('app:userlogin')               
        return render(request, 'signup.html')


class profile(LoginRequiredMixin,TemplateView):
    template_name='profile.html'
    def get_context_data(self, **kwargs):
        eco=super().get_context_data(**kwargs)
        # mob=self.kwargs.get('pk')
        mob=self.request.user
        uso=CustomUser.objects.get(mobile=mob)
        eco['uso']=uso
        eco['mixname']=self.request.session.get('mixname')
        eco['ch']=Choice.objects.all()
        eco['cart']=UserList.objects.values('user_product').filter(owner_list=self.request.user).count()
        return eco
    def post(self,request):    
        userval=request.POST.get('value')
        return redirect('app:search',userval)


@login_required
def passwordupdate(request):
    if request.method=='POST':
        npas=request.POST['pas']
        cuser=request.user
        userobj=CustomUser.objects.filter(mobile=cuser)
        if userobj:
            userobj[0].set_password(npas)
            userobj[0].save()
            return redirect('app:userlogin')
    return render(request,'updateuser.html')


@login_required
def userlogout(request):
    logout(request)
    return redirect('app:index')


def forgotpassword(request):
    if request.method=='POST':
        mob=request.POST['mob']
        pas=request.POST['pas']
        co=CustomUser.objects.filter(mobile=mob)
        if co:
            co[0].set_password(pas)
            co[0].save()
            return redirect('app:userlogin')
    return render(request,'forgotpasword.html')


def search_item(request,ch):
    if request.method=='POST':
        userval=request.POST.get('value')
        return redirect('app:search',userval)
    query = Q()
    for word in ch.split():
        query &= (
            Q(title__icontains=word) |
            Q(description__icontains=word) |
            Q(choice=word)
           
            )

    prochoice = Product.objects.filter(query).distinct()
    # prochoice=Product.objects.filter(Q(choice=ch[0]) |Q(title__contains=ch[0])| Q(description__contains=ch[0]))
    mixname=request.session.get('mixname')
    print(prochoice)
    print('this is ch ',ch)
    ch=Choice.objects.all()
    cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
    d={'prochoice':prochoice,'mixname':mixname,'ch':ch,'cart':cart}
    return render(request,'users/search_items.html',d)


def product(request,ptitle):
    if request.method=='POST':
        userval=request.POST.get('value')
        return redirect('app:search',userval)
    products=Product.objects.filter(title=ptitle)
    mixname=request.session.get('mixname')
    ch=Choice.objects.all()
    prod2=Product.objects.all()[:4]
    cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
    boolval=UserList.objects.filter(user_product=products[0]).exists()
    d={'products':products,'mixname':mixname,'ch':ch,'prod2':prod2,'cart':cart,'boolval':boolval}
    return render(request,'users/display_product.html',d)


@login_required
def addcart(request,title):
    productobj=Product.objects.get(title=title)
    currentuser=request.user
    UserList.objects.get_or_create(owner_list=currentuser,user_product=productobj)
    return redirect('app:cart')


@login_required
def cart(request):
    if request.method=='POST':
        userval=request.POST.get('value')
        return redirect('app:search',userval)
    cuser=request.user
    usercartlist=UserList.objects.filter(owner_list=cuser)
    mixname=request.session.get('mixname')
    ch=Choice.objects.all()
    if usercartlist:
        totalprice=0
        for us in usercartlist:
            totalprice+=us.user_product.price     
        cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
        d={'usercartlist':usercartlist,'totalprice':totalprice,'mixname':mixname,'ch':ch,'cart':cart}
        return render(request,'users/cart.html',d)
    return render(request,'users/cart.html',{'mixname':mixname,'ch':ch})


def cardremove(request,title):
    productobj=Product.objects.get(title=title)
    UserList.objects.filter(user_product=productobj).delete()
    return redirect('app:cart')


@login_required
def useraddressform(request):
    mixname=request.session['mixname']
    ch=Choice.objects.all()
    form=useraddmodelform()
    cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
    d={'mixname':mixname,'ch':ch,'form':form,'cart':cart}
    if request.method=='POST':
        userval=request.POST.get('value')
        if userval:
            return redirect('app:search',userval)
        addobj=useraddmodelform(request.POST)
        if addobj.is_valid():
            nmao=addobj.save(commit=False)
            nmao.user_list=request.user
            nmao.save()
            return redirect('app:useradderssdisplay')
        return HttpResponse('invalid data')
    return render(request,'useraddress/createaddresspage.html',d)


class updateuseraddress(LoginRequiredMixin,UpdateView):
    model=DeliveryAddress
    form_class=useraddmodelform
    # fields='__all__'
    template_name='useraddress/createaddresspage.html'
    success_url=reverse_lazy('app:useradderssdisplay')
    def form_valid(self, form):
        form.instance.user_list = self.request.user
        return super().form_valid(form)
    
    def get_context_data(self,**kwargs):
        eco=super().get_context_data(**kwargs)
        eco['ch']=Choice.objects.all()
        eco['mixname']= self.request.session.get('mixname')
        return eco


@login_required
def useradderssdisplay(request):
    if request.method=='POST':
        newadd=request.POST.get('btn')
        if request.POST.get('spcbtn'):
            edbtn,vall=request.POST.get('spcbtn').split('_')
        else:
            edbtn=0  
        if newadd=='+ enter new address':
            return redirect('app:useraddressform')
        elif edbtn=='Edit':
            uas=DeliveryAddress.objects.filter(user_list=request.user)
            dd=DeliveryAddress.objects.get(pk=uas[0].pk)
            return redirect('app:updateuseraddress',pk=vall)
        elif edbtn=='Delete':
            # uas=DeliveryAddress.objects.filter(user_list=request.user)   
            dd=DeliveryAddress.objects.get(pk=vall).delete()

    ch=Choice.objects.all()
    mixname=request.session.get('mixname')
    useradd=DeliveryAddress.objects.filter(user_list=request.user)  
    cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
    d={'ch':ch,'mixname':mixname,'useradd':useradd,'cart':cart}
    return render(request,'useraddress/useradderssdisplay.html',d)


@login_required
def address_user_book(request,pk,prodpk=None):
    print('this is primary value',pk)
    if prodpk==None:
        ucart=UserList.objects.filter(owner_list=request.user)
        prodobj=[item.user_product for item in ucart ]  
    else:      
        prodobj=Product.objects.filter(pk=prodpk)
    amount=0
    for obj in prodobj:
        amount+=obj.price
    useradd=DeliveryAddress.objects.filter(user_list=request.user)
    print(useradd)
    if useradd:
        selectedadd=useradd[0]   
    else:
        selectedadd=[]
    selectedadd=DeliveryAddress.objects.get(pk=pk)
    print(selectedadd.name,selectedadd.address_type,selectedadd.locality,selectedadd.pincode,selectedadd.city)
    alluseraddress=DeliveryAddress.objects.exclude(pk=pk)
    ch=Choice.objects.all()
    mixname=request.session.get('mixname')
    cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
    d={'selectedadd':selectedadd,'alluseraddress':alluseraddress,'ch':ch, 'prodobj':prodobj, 'amount':amount,  'mixname':mixname,'cart':cart}
    return render(request,'useraddress/change_add_address.html',d)


@login_required
def change_add_address(request,pk=None):
    if pk==None:
        ucart=UserList.objects.filter(owner_list=request.user)
        prodobj=[item.user_product for item in ucart ]
        propk=None 
    else:
        prodobj=Product.objects.filter(pk=pk)
        propk=prodobj[0].pk
    print(prodobj,'this is product object')
    amount=0
    for obj in prodobj:
        amount+=obj.price
    useradd=DeliveryAddress.objects.filter(user_list=request.user)
    if useradd:
        selectedadd=useradd[0]   
    else:
        selectedadd=[]

    request.session['amount']=amount
    ch=Choice.objects.all()
    alluseraddress=useradd
    mixname=request.session.get('mixname')
    cart=UserList.objects.values('user_product').filter(owner_list=request.user).count()
    d={'ch':ch,'mixname':mixname,'prodobj':prodobj,'selectedadd':selectedadd,'alluseraddress':alluseraddress,'amount':amount,'cart':cart,'propk':propk}
    return render(request,'useraddress/change_add_address.html',d)


@login_required
def payment(request):
    price=request.session.get('amount')
    d={'price':price}
    return render(request,'users/payment_page.html',d)






