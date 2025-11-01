from django.db import models

# Create your models here.
class Login(models.Model):
    login_id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=50)
    password=models.TextField()
    status=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_login'



class UserRegister(models.Model):
    user_id=models.AutoField(primary_key=True)
    login=models.ForeignKey(Login, on_delete=models.CASCADE)
    Name=models.CharField(max_length=50, null=True)
    phone_number=models.BigIntegerField(null=True)
    Email=models.CharField(max_length=50)
    Address=models.TextField()
    class Meta:
        db_table='tbl_user_register' 



class Category(models.Model):
    cat_id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)
    # description = models.TextField( null=True)
    class Meta:
        db_table = 'tbl_category'



class Item(models.Model):
    item_id=models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    year=models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='item_images/')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    user = models.ForeignKey(UserRegister, on_delete=models.CASCADE)  # Item posted by a user
    status = models.CharField(max_length=50, choices=[('Available', 'Available'), ('Sold', 'Sold')], default='Available')
    class Meta:
        db_table = 'tbl_item'



class Request(models.Model):
    r_id=models.AutoField(primary_key=True)
    item= models.ForeignKey(Item, on_delete=models.CASCADE) 
    item_name = models.CharField(max_length=255)  
    user = models.ForeignKey(UserRegister, on_delete=models.CASCADE) 
    message = models.TextField() 
    status = models.CharField(max_length=50, choices=[('Pending', 'Pending'), ('Accepted', 'Accepted'), ('Rejected', 'Rejected')], default='Pending')  # Status of the request
    class Meta:
        db_table = 'tbl_request'




# class Complaint(models.Model):
#     cmp_id = models.AutoField(primary_key=True)  
#     date = models.DateTimeField(auto_now_add=True) 
#     complaint = models.TextField() 
#     reply = models.TextField(blank=True, null=True)  
#     user = models.ForeignKey(UserRegister, on_delete=models.CASCADE) 

#     class Meta:
#         db_table = 'tbl_complaint'



class Feedback(models.Model):
    fd_id = models.AutoField(primary_key=True)  
    date = models.DateTimeField(auto_now_add=True) 
    feedback = models.TextField() 
    reply = models.TextField(blank=True, null=True) 
    user = models.ForeignKey(UserRegister, on_delete=models.CASCADE) 

    class Meta:
        db_table = 'tbl_feedback'