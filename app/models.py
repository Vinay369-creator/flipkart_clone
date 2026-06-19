from django.db import models
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin,BaseUserManager
from django.conf import settings


class manager(BaseUserManager):
    def create_user(self,email,mobile,firstname,lastname,password):
        if not email:
            raise ValueError('it is not a valid email')
        ne=self.normalize_email(email)
        uo=self.model(email=ne,mobile=mobile,firstname=firstname,lastname=lastname)
        uo.set_password(password)
        uo.save()
        return uo
    
    def create_superuser(self,email,mobile,firstname,lastname,password):
        suo=self.create_user(email,mobile,firstname,lastname,password)
        suo.is_superuser=True
        suo.is_staff=True
        suo.save()


class CustomUser(AbstractBaseUser,PermissionsMixin):
    email=models.EmailField()
    mobile=models.CharField(max_length=10,primary_key=True)
    firstname=models.CharField(max_length=100)
    lastname=models.CharField(max_length=100)
    profile=models.ImageField()
    is_active=models.BooleanField(default=True)
    is_staff=models.BooleanField(default=False)
    is_superuser=models.BooleanField(default=False)
    USERNAME_FIELD='mobile'
    REQUIRED_FIELDS=['email','firstname','lastname']
    objects=manager()


class Choice(models.Model):
    choice=models.CharField(max_length=50,primary_key=True)
    def __str__(self):
        return self.choice


class Product(models.Model):
    choice=models.ForeignKey(Choice,on_delete=models.CASCADE, default=None)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=200)
    price=models.PositiveIntegerField()
    photo=models.ImageField(null=True,blank=True)
    rating=models.CharField(blank=True,null=True)
    def __str__(self):
        return self.title


class UserList(models.Model):
    owner_list=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    user_product=models.ForeignKey(Product,on_delete=models.CASCADE,default=None)


class DeliveryAddress(models.Model):
    add_choice=[('Home','Home'),('Office','Office')] 
    STATE_CHOICES = [('Andhra Pradesh', 'Andhra Pradesh'),('Arunachal Pradesh', 'Arunachal Pradesh'),('Assam', 'Assam'),('Bihar', 'Bihar'),
        ('Chhattisgarh', 'Chhattisgarh'), ('Goa', 'Goa'), ('Gujarat', 'Gujarat'), ('Haryana', 'Haryana'),('Himachal Pradesh', 'Himachal Pradesh'),
        ('Jharkhand', 'Jharkhand'),('Karnataka', 'Karnataka'),('Kerala', 'Kerala'),('Madhya Pradesh', 'Madhya Pradesh'),('Maharashtra', 'Maharashtra'),
        ('Manipur', 'Manipur'),('Meghalaya', 'Meghalaya'),('Nagaland', 'Nagaland'),('Odisha', 'Odisha'),('Punjab', 'Punjab'),('Rajasthan', 'Rajasthan'),
        ('Sikkim', 'Sikkim'),('Tamil Nadu', 'Tamil Nadu'),('Telangana', 'Telangana'),('Tripura', 'Tripura'),('Uttar Pradesh', 'Uttar Pradesh'),
        ('Uttarakhand', 'Uttarakhand'),('West Bengal', 'West Bengal'),]
    

    user_list=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    mobile=models.IntegerField(max_length=10)
    pincode=models.CharField(max_length=6)
    locality=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100,choices=STATE_CHOICES)
    address_type=models.CharField(max_length=50,choices=add_choice)
    alternative_mobile=models.IntegerField(max_length=10,null=True,blank=True)
    landmark=models.CharField(max_length=100,null=True,blank=True)


class UserSearch(models.Model):
    user_list=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    searchistory=models.CharField(max_length=100)
    