from django.shortcuts import render,redirect
from product_app.models import *
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from product_app.forms import *
from django.db.models import Q
from django.contrib.auth.forms import AuthenticationForm

# Create your views here.
@login_required
def dashboard(req):
    dash_data = ProductModel.objects.all()

    search_option = req.GET.get('search_filter')
    
    if search_option:
        dash_data = ProductModel.objects.filter(
            Q(name__icontains = search_option)
        )
    context={
        'dash_dic':dash_data
    }
    return render(req,'Dashboard.html',context)


@login_required
def product(req):
    product_data = ProductModel.objects.filter(created_by=req.user)
    context={
        'product_dic':product_data
    }
    return render(req,'product.html',context)


def add_product(req):
    if req.method == 'POST':
        forms_data = productForms(req.POST, req.FILES)
        if forms_data.is_valid():
            product = forms_data.save(commit=False)
            product.total_amount = product.price * product.qty
            product.created_by = req.user
            product.save()
            return redirect('product')
    else:
        forms_data = productForms()

    context={
        'forms_data':forms_data
    }

    return render(req,'add_product.html',context)

def edit(req,myid):
    edit_data = ProductModel.objects.get(id=myid)
    if req.method == 'POST':
        forms_data = productForms(req.POST, req.FILES, instance=edit_data)
        if forms_data.is_valid():
            product = forms_data.save(commit=False)
            product.total_amount = product.price * product.qty
            product.created_by = req.user
            product.save()
            return redirect('product')
    else:
        forms_data = productForms(instance=edit_data)

    context={
        'forms_data':forms_data
    }

    return render(req,'edit.html',context)


def delete(req,myid):
    delete_data = ProductModel.objects.get(id=myid)
    delete_data.delete()

    return redirect('product')



def signup_view(req):
    forms_data = RegisterForm()
    if req.method == 'POST':
        forms_data = RegisterForm(req.POST)
        if forms_data.is_valid():
            forms_data.save()
            return redirect('login_view')

            

    context={
        'forms_dic':forms_data
    }
                                                                                # if req.method == 'POST':
                                                                                #     username=req.POST.get('username')
                                                                                #     full_name=req.POST.get('full_name')
                                                                                #     Phone_number=req.POST.get('Phone_number')
                                                                                #     email=req.POST.get('email')
                                                                                #     password=req.POST.get('password')
                                                                                #     cpassword=req.POST.get('cpassword')
                                                                                    
                                                                                #     if password == cpassword:
                                                                                #         ProductUserModel.objects.create_user(
                                                                                #         username=username,
                                                                                #         full_name=full_name,
                                                                                #         phone_number=Phone_number,
                                                                                #         email=email,
                                                                                #         password=password
                                                                                
                                                                                #     )
                                                                                #     return redirect('login_view')
    
    return render(req,'signup.html',context)

def login_view(req):
    form_data = AuthenticationForm()
    if req.method == 'POST':
        form_data = AuthenticationForm(req, data = req.POST)
        if form_data.is_valid():
            user = form_data.get_user()
            login(req,user)
            return redirect('dashboard')
    context={
        'forms_dic':form_data
    }


    # if req.method == 'POST':
    #     username=req.POST.get('username')
    #     password=req.POST.get('password')

    #     user = authenticate(req,username=username, password=password)
    #     if user:
    #         login(req,user)
    #         return redirect('dashboard')
    return render(req,'login.html',context)

@login_required
def logout_view(req):
    logout(req)
    return redirect('login_view')