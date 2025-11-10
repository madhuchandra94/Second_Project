from django.contrib import messages
from django.shortcuts import render,redirect, get_object_or_404
from .forms import UserSignUpform, UserLoginForm
from .models import UserModel
from django.core.paginator import Paginator
from django.contrib.auth.hashers import check_password
from django.contrib.auth import authenticate, login
# Create your views here.

# SignUp Form -----
def signup_view (request):
    if request.method == "POST":
        userForm = UserSignUpform(request.POST or None)
        if userForm.is_valid():
            user_instance = userForm.save(commit=False) # Get Model instance but don't save Yet
            user_instance.full_clean() # Perform Model Level validation
            user_instance.save() # save to DB                                                     
            messages.success(request,'Registered Successfully')
            userForm = UserSignUpform()  # Clear the form
            return redirect('login')
        else:
            messages.warning(request,'Form is not valid!')
    else:
        userForm = UserSignUpform()
    return render(request, 'TestProject2/SignUpPage.html',{'form':userForm})

def LoginPageView(request):
    if request.method == "POST":
        login_form  = UserLoginForm(request.POST)
        if login_form .is_valid():
            email = login_form .cleaned_data.get('Email')
            password = login_form .cleaned_data.get('Password')
            # user = UserModel.objects.filter(Email=email, Password=password).first()
            try:
                # Try to find the user by email
                user = UserModel.objects.get(Email=email)

                # Check password match (Note: Don't use plain-text passwords in real apps!)
                # if check_password(password, user.Password): # used for hashed password checking 
                # if check_password(password, user.Password):
                if user.Password == password:
                    if not user.is_active:
                        messages.warning(request, "Your account is not active yet.")
                    else:
                        messages.success(request, "Login Successfull")
                        # Set session or redirect to dashboard/home
                        return redirect('successPage')  
                else:
                    messages.error(request, "Incorrect Password")

            except UserModel.DoesNotExist:
                messages.error(request, "Email does not exist")
    else:
        login_form  = UserLoginForm()
    return render(request, 'TestProject2/LoginPage.html',{'form':login_form })

def AdminPageView(request):
    all_data = UserModel.objects.all().order_by('-id')
    
    # Paginating logic
    #  Django’s built-in Paginator to split the data into pages of 10 records each.
    paginator = Paginator(all_data, 10)
    
    #  Gets the current page number from the query string (like ?page=2).
    page_num = request.GET.get('page')
    
    # Retrieves the correct page of data.
    # .get_page() is safe — returns a valid page or the last one if an invalid number is given.
    final_data = paginator.get_page(page_num)
    
    # Getting Total Number of pages
    # Calculates the total number of pages for looping in templates.
    total_pages  = final_data.paginator.num_pages

    
    return render(request, 'TestProject2/AdminPage.html',{'data':final_data, 
                                                          'lastPage':total_pages ,
                                                        #   'totalPageList':[n+1 for n in range(total_pages )],
                                                        'totalPageList': final_data.paginator.page_range})
    

def ActivateUser(request, id):
    user = get_object_or_404(UserModel, id=id)
    user.is_active = True
    user.save()
    return redirect('adminPage')

def DeactivateUser(request,id):
    user_obj = get_object_or_404(UserModel, id=id)
    user_obj.is_active = False
    user_obj.save()
    return redirect('adminPage')


def SuccesPage(request):
    return render(request,'TestProject2/success.html')
    
def forgotpassword(request):
    return render(request, 'TestProject2/forgotpassword.html')