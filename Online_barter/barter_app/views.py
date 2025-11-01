from django.shortcuts import render,HttpResponse,redirect
from .models import *
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import authenticate
from django.core.files.storage import FileSystemStorage
from datetime import date,datetime,timedelta
from django.contrib.auth import logout
from django.utils.timezone import now

# Create your views here.




def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')

def user_login(request):
    return render(request,'login.html')


def user_registration(request):
    return render(request,'user_registration.html')


def login_action(request):
    u = request.POST.get("username")
    p = request.POST.get("password")

    obj = authenticate(username=u, password=p)
    
    if obj is not None:
        if obj.is_superuser:
            request.session['aname'] = u
            request.session['slogid'] = obj.id
            return redirect('admin_home')
        else:
            messages.add_message(request, messages.INFO, 'Invalid User.')
            return redirect('user_login')
    else:
        try:
            obj1 = Login.objects.get(username=u)
            
            if obj1.password == p: 
                request.session['uname'] = u
                request.session['slogid'] = obj1.login_id
                return redirect('user_home')  

            else:
                messages.add_message(request, messages.INFO, 'Invalid credentials.')
                return redirect('user_login')

        except Login.DoesNotExist:
            messages.add_message(request, messages.INFO, 'Invalid username or password.')
            return redirect('user_login')




from django.contrib.auth.hashers import make_password

def user_action(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        
        username_exists = Login.objects.filter(username=username).exists()

        if username_exists:
            messages.add_message(request, messages.INFO, 'Username already exists. Registration failed.')
            return redirect('user_registration')
        else:
            password = request.POST.get("password")

            # hashed_password = make_password(password) # Securely hash the password
            # tbl1 = Login(username=username, password=hashed_password, status="Approved") 
             
            tbl1 = Login(username=username, password=password, status="Approved")  
            tbl1.save()
            obj = Login.objects.get(username=username)

            u = UserRegister(
                login=obj,
                Name=request.POST.get("Name"),
                phone_number=request.POST.get("phone"),
                Email=request.POST.get("Email"),
                Address=request.POST.get("Address")
            )
            u.save()
            messages.add_message(request, messages.INFO, 'Registered successfully.')
            return redirect('user_registration')
    else:
        return render(request, 'user_registration.html')
    


def admin_home(request):
    if 'aname' in request.session:
     return render(request,'Master/index.html')
    else:
      return redirect('user_login')
    
    
def admin_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')



def user_home(request):
    if 'uname' in request.session:
     data=UserRegister.objects.get(login_id= request.session['slogid'])
     request.session['user_id']=data.user_id
     return render(request,'user/index.html')
    else:
      return redirect('user_login')   
    

def user_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')



def profile(request):
    if 'uname' not in request.session:
        return redirect('user_login')
    if request.method == 'POST':
        try:
            obj = UserRegister.objects.get(user_id=request.POST.get("user"))
            obj.Name = request.POST.get("Name")
            obj.Email = request.POST.get("Email")
            obj.phone_number = request.POST.get("phone_number")
            obj.Address = request.POST.get("Address")
            obj.save()
            messages.success(request, 'Updated successfully..')
            return redirect('profile')
        except UserRegister.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('profile')

    data = UserRegister.objects.get(user_id=request.session['user_id'])
    return render(request,'user/user_profile.html', {"data": data})
   





def add_category(request):
    if 'aname' not in request.session:
        return redirect('user_login')
    
    if request.method == 'POST':
        category_name = request.POST.get("name")
        category_description = request.POST.get("description")
        
        if Category.objects.filter(name=category_name).exists():
            messages.error(request, 'Category with this name already exists!')
        else:
            obj = Category()
            obj.name = category_name
            obj.save()
            messages.success(request, 'Category added successfully!')
        
        return redirect('add_category')
    
    data = Category.objects.all()
    return render(request, 'master/add_category.html', {"data": data})



def remove_category(request):
    if 'aname' not in request.session:
        return redirect('user_login')
    
    obj=Category.objects.get(cat_id=request.GET.get('cat_id'))
    obj.delete()
    messages.success(request, 'Category removed successfully.')
    return redirect('add_category')




def add_item(request):
    if 'uname' not in request.session:  # Check for user session
        return redirect('user_login')  # Redirect to login if not logged in
    user=UserRegister.objects.get(login_id= request.session['slogid'])
    if request.method == 'POST':
        obj = Item()
        obj.title = request.POST.get("title")
        obj.description = request.POST.get("description")
        obj.price = request.POST.get("price")
        obj.year = request.POST.get("year")
        obj.status ='Available'
        obj.user=user
        
       # Handling category in the view
        category_id = request.POST.get("category")
        if category_id:
            obj.category = Category.objects.get(cat_id=category_id)  

        
        if 'image' in request.FILES:
            obj.image = request.FILES['image']
        
        obj.save()
        messages.success(request, 'Item added successfully!')
        return redirect('add_item')  

    cat = Category.objects.all() 
    return render(request, 'user/add_item.html', {'cat': cat})


     



def my_item(request):
    if 'uname' not in request.session:  
        return redirect('user_login') 
    
    items = Item.objects.filter(user_id=request.session['user_id'])
    return render(request, 'user/my_item.html', {'items': items})

def remove_item(request):
    if 'uname' not in request.session:  
        return redirect('user_login') 
    obj=Item.objects.get(item_id=request.GET.get('item_id'))
    obj.delete()
    messages.success(request, 'Item removed successfully.')
    return redirect('my_item')


from django.db.models import Q  # For flexible search queries

def item_list(request):
    if 'uname' not in request.session:  
        return redirect('user_login') 
    
    query = request.GET.get('q')
    items = Item.objects.exclude(status='Sold')
    
    if query:
        items = items.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )

    return render(request, 'user/item_list.html', {
        'items': items,
        'query': query
    })




def buy_item(request):
    if 'uname' not in request.session:  
        return redirect('user_login') 
    
    user = UserRegister.objects.get(login_id=request.session['slogid'])

    if request.method == 'POST':
        item_id = request.POST.get("item_id")
        item_name = request.POST.get("item_name")
        message = request.POST.get("message")

        if item_id and item_name and message:
            # Check if the user has already requested this item
            if Request.objects.filter(user=user, item_id=item_id).exists():
                messages.error(request, 'You have already requested this item.')
                return redirect('item_list')
            
            item = Item.objects.get(item_id=item_id)
            
            obj = Request()
            obj.item = item  
            obj.item_name = item_name  
            obj.message = message  
            obj.status = 'Pending'
            obj.user = user
            obj.save()
            messages.success(request, 'Item requested successfully!')
            return redirect('item_list')  

    item = Item.objects.get(item_id=request.GET.get("item_id"))
    return render(request, 'user/buy_item.html', {'item': item})









def product_request(request):
    if 'uname' not in request.session:
        return redirect('user_login')

    user_id = request.session['user_id']

    items = Item.objects.filter(user_id=user_id).exclude(status='sold')


    product_data = []

    for item in items:
        requests = Request.objects.filter(item=item)
        product_data.append({
            'item': item,
            'requests': requests
        })

    return render(request, 'user/product_request.html', {'product_data': product_data})

def product_history(request):
    if 'uname' not in request.session:
        return redirect('user_login')

    user_id = request.session['user_id']

    items = Item.objects.filter(user_id=user_id, status='sold')

    product_data = []

    for item in items:
        requests = Request.objects.filter(item=item)
        product_data.append({
            'item': item,
            'requests': requests
        })

    return render(request, 'user/product_history.html', {'product_data': product_data})

def purchase_history(request):
    if 'uname' not in request.session:
        return redirect('user_login')

    user_id = request.session['user_id']

    data = Request.objects.filter(user_id=user_id)

    # data = []

    # for item in items:
    #     requests = Request.objects.filter(item=item)
    #     product_data.append({
    #         'item': item,
    #         'requests': requests
    #     })

    return render(request, 'user/purchase_history.html', {'data': data})

def cancel(request):
    if 'uname' not in request.session:  
        return redirect('user_login') 
    obj=Request.objects.get(r_id=request.GET.get('r_id'))
    obj.delete()
    messages.success(request, 'Requet Cancelled.')
    return redirect('purchase_history')

def approve_request(request):
    if request.method == 'POST':
        r_id = request.POST.get('r_id')  
        approved_request = Request.objects.get(r_id=r_id)
        
        product = approved_request.item  
        approved_request.status = 'Approved'
        approved_request.save()

        # Update all other requests for the same product to 'Rejected'
        other_requests = Request.objects.filter(item=product).exclude(r_id=approved_request.r_id)
        other_requests.update(status='Rejected')

        product.status = 'Sold'
        product.save()
        messages.success(request, 'Product approved and marked as sold successfully!')
        return redirect('product_request')



def feedback(request):
    if 'uname' not in request.session:
        return redirect('user_login')
    
    user = UserRegister.objects.get(login_id=request.session['slogid'])

    if request.method == 'POST':
        feedback_text = request.POST.get("feedback")
        if feedback_text:
            Feedback.objects.create(
                feedback=feedback_text,
                date=now(),
                user=user
            )
            messages.success(request, 'Submitted successfully')
            return redirect('feedback')
    data = Feedback.objects.filter(user=user)
    return render(request, 'user/feedback.html',{'data': data})

def view_feedback(request):
    data = Feedback.objects.all()
    return  render(request,'master/feedback.html', {'data': data})

def reply(request):
    if 'aname' in request.session:
        if request.method == 'POST':
            fd_id = request.POST['fd_id']
            reply = request.POST['reply']
            Feedback.objects.filter(fd_id=fd_id).update(reply=reply)
            messages.success(request, 'Submitted successfully')
            return redirect('view_feedback')
        else:
            return redirect('view_feedback')
    else:
        return redirect('user_home')
    

def user_list(request):
    data = UserRegister.objects.all()
    return  render(request,'master/user_list.html', {'data': data})

def barter(request):
    data = Request.objects.filter( status='Approved')
    return  render(request,'master/barter.html', {'data': data})