from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from . forms import RegisterForm
from django.contrib.auth import login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from reviews.models import CodeSubmission


class RegisterView(View):
    def get(self,request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        form = RegisterForm()
        return render(request,'accounts/register.html',{'form':form})
    def post(self,request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Account Created Successfully')
            return redirect('login')
        return render(request,'accounts/register.html',{'form':form})


class LoginView(View):
    def get(self,request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        form = AuthenticationForm()
        return render(request,'accounts/login.html',{'form':form})
    def post(self,request):
        form = AuthenticationForm(data=request.POST)
        if form.is_valid() == True:
            user = form.get_user()
            login(request,user)
            messages.success(request,'Login Successfull')
            return redirect('dashboard')
        return render(request,'accounts/login.html',{'form':form})

    
class DashboardView(LoginRequiredMixin,View):
    def get(self,request):
        submissions = CodeSubmission.objects.filter(user=request.user).order_by('-created_at')
        return render(request,'accounts/dashboard.html',{'submissions':submissions})

class ReviewHistoryView(LoginRequiredMixin, View):
    def get(self, request):
        submissions = CodeSubmission.objects.filter(user=request.user).order_by('-created_at')
        return render(request,'accounts/review_history.html',{'submissions': submissions})

class LogoutView(View):
    def post(self,request):
        logout(request)
        messages.success(request,'You have been logged out successfully')
        return redirect('login') 

class CodeSubmissionDetailView(LoginRequiredMixin,View):
    def get(self,request,pk):
        submission = get_object_or_404(CodeSubmission,pk=pk,user=request.user)
        return render(request,'reviews/submission_detail.html',{'submission':submission})

    
