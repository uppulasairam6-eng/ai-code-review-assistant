from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import CodeSubmissionForm



class CodeSubmissionView(LoginRequiredMixin,View):
    def get(self,request):
        form = CodeSubmissionForm()
        return render(request,'reviews/submit_code.html',{'form':form})
    def post(self,request):
        form = CodeSubmissionForm(request.POST)
        if form.is_valid() == True:
            submission = form.save(commit=False)
            submission.user = request.user
            submission.save()
            return redirect('dashboard')
        return render(request,'reviews/submit_code.html',{'form':form})
