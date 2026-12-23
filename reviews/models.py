from django.db import models
from django.conf import settings

class CodeSubmission(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    source_code = models.TextField()
    programming_language = models.CharField(max_length=50,default='Python')
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title

