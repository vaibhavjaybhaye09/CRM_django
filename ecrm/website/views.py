from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .forms import SignUpForm,RecordForm
from .models import Rcord

# Create your views here.

def home(request):
  rec = Rcord.objects.all()
  
  
  if request.method == 'POST':
    username = request.POST['username']  
    password = request.POST['password'] 
    
    #authenticate
    user = authenticate(request, username = username , password = password)
    if user is not None :
      login(request,user)
      messages.success(request, 'You have been loged succefully')
      return redirect('home')
    else:
      messages.success(request, "Error login retry")
      return redirect('home')  
  else:
    return render(request, 'website/home.html', {'rec':rec})


def register_user(request):
  if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            #authenticate and login
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            user = authenticate(username = username, password = password)
            login(request, user)
            messages.success(request, "you hav succssfuully register")
            return redirect('home')
        else:
             return render(request, 'website/register.html', {'form': form})
  else:     
   form =SignUpForm()
   return render(request, 'website/register.html',{'form': form})
  

def logout_user(request):
  logout(request)
  messages.success(request, "logout succsesfully")
  return redirect('home')






def create(request):
   if request.method == "POST":
     form = RecordForm(request.POST)
     if form.is_valid():
            form.save()
            messages.success(request, "Record created succesfully")
            return redirect('home')
     else:
            messages.error(request, "Please correct the errors below.")
            return render(request, 'website/create.html', {'form': form})
   else:
         messages.success(request,"in valid your form try again")
         form = RecordForm()
   return render(request, 'website/record.html',{'form':form})
      

def update(request,pk):
   form = get_object_or_404(Rcord,pk = pk)
   if request.method == 'POST':
      form = RecordForm(request.POST, instance=form)
      if form.is_valid():
         form.save()
         messages.success(request, "form updated succesfully")
         return redirect('home')
   else:
       form = RecordForm(instance=form)
   return render(request, 'website/update.html',{'form': form})
   
def delete(request, pk):
   record = get_object_or_404(Rcord,pk=pk)
   record.delete()
   messages.success(request , "delete record succesfully")
   return redirect('home')
      