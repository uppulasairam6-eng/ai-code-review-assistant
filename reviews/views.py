
import logging
from django.shortcuts import render, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import StreamingHttpResponse
from .forms import CodeSubmissionForm
from .models import CodeReview, CodeSubmission
from .ai_service import review_code_stream


logger = logging.getLogger(__name__)


class CodeSubmissionView(LoginRequiredMixin, View):

    def get(self, request):
        form = CodeSubmissionForm()

        return render(
            request,
            'reviews/submit_code.html',
            {'form': form}
        )

    def post(self, request):
        form = CodeSubmissionForm(request.POST)

        if form.is_valid():
            submission = form.save(commit=False)
            submission.user = request.user
            submission.save()

            review = CodeReview.objects.create(
                submission=submission,
                review_result="",
                status="PENDING"
            )

            def generate_review():
                review_result = ""

                try:
                    for chunk in review_code_stream(
                        submission.source_code,
                        submission.programming_language
                    ):
                        review_result += chunk
                        yield chunk

                    review.review_result = review_result
                    review.status = 'COMPLETED'
                    review.save(
                        update_fields=['review_result', 'status']
                    )

                except Exception:
                    logger.exception(
                        "Failed to generate review for submission %s",
                        submission.id
                    )

                    review.review_result = review_result
                    review.status = 'FAILED'
                    review.save(
                        update_fields=['review_result', 'status']
                    )

                    yield (
                        "\n\nSorry, something went wrong while "
                        "generating your code review. Please try again later."
                    )

            response = StreamingHttpResponse(
                generate_review(),
                content_type='text/plain'
            )

            return response

        return render(
            request,
            'reviews/submit_code.html',
            {'form': form}
        )


class CodeSubmissionDetailView(LoginRequiredMixin, View):

    def get(self, request, pk):
        submission = get_object_or_404(
            CodeSubmission,
            pk=pk,
            user=request.user
        )

        review = get_object_or_404(
            CodeReview,
            submission=submission
        )

        return render(
            request,
            'reviews/submission_detail.html',
            {
                'submission': submission,
                'review': review
            }
        )
