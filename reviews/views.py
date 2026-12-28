from django.shortcuts import render, redirect,get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import CodeSubmissionForm
from .models import CodeReview,CodeSubmission
from .ai_service import review_code



class CodeSubmissionView(LoginRequiredMixin,View):
    def get(self,request):
        form = CodeSubmissionForm()
        return render(request,'reviews/submit_code.html',{'form':form})
    def post(self, request):
        form = CodeSubmissionForm(request.POST)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.user = request.user
            submission.save()
            result = review_code(submission.source_code,submission.programming_language)
            CodeReview.objects.create(submission=submission, review_result=result)
            return redirect('dashboard')
        return render(request, 'reviews/submit_code.html', {'form': form})


class CodeSubmissionDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        submission = get_object_or_404(CodeSubmission,pk=pk,user=request.user)
        review = get_object_or_404(CodeReview,submission=submission)
        return render(request, 'reviews/submission_detail.html', {'submission': submission, 'review': review })