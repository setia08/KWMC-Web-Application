from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from embed_video.fields import EmbedVideoField

class Batch(models.Model):
    users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='batches',blank=True)    
    code = models.CharField(max_length=50)
    def __str__(self):
        return self.code

class Post(models.Model):
    title=models.CharField(max_length=20,blank=True)
    description=models.CharField(max_length=20,blank=True)
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return self.title

class User(AbstractUser):
    phone_number=models.CharField(max_length=20,blank=True,null=True)
    is_approved=models.BooleanField(default=False)
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True)
    is_phone_verified=models.BooleanField(default=False)
    otp=models.CharField(max_length=6)


class Test_name(models.Model):
    title=models.CharField(max_length=255)
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True)
    duration = models.PositiveIntegerField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    def __str__(self):


        return self.title

class Test(models.Model):
    test=models.ForeignKey(Test_name,on_delete=models.SET_NULL, null=True)
    Answer = models.TextField(null=True)
    Question = models.CharField(max_length=225)
    allow_response=models.BooleanField(default=False)


class Ques_test_add(models.Model):
    project=models.ForeignKey(Test,on_delete=models.CASCADE)
    Question_save=models.FileField(blank=True)
    
class Response(models.Model):
    Answer=models.CharField(max_length=225)
    answer_to=models.ForeignKey(Test_name,on_delete=models.SET_NULL,null=True)
    User_Who_Answer=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField()


class Answer(models.Model):
    user=models.ManyToManyField(User,related_name="Sub_ans",blank=False) # type: ignore
    batch=models.ForeignKey(Batch,on_delete=models.SET_NULL,null=True)
    Answers=models.CharField(max_length=225)

class Results_Answe(models.Model):
    score=models.IntegerField()
    user=models.ForeignKey(User,related_name="Result_ans",blank=False,on_delete=models.CASCADE) # type: ignore
    batch=models.ForeignKey(Batch,on_delete=models.SET_NULL,null=True)
    def __str__(self):
        return f"{self.user} scored {self.score} "
    
class check_if_user_given(models.Model):
    is_visible=models.BooleanField(default=False)
    test=models.ForeignKey(Test,related_name="Check_response",blank=False,on_delete=models.CASCADE)
    user=models.ForeignKey(User,related_name="USer",blank=False,on_delete=models.CASCADE)
    is_given=models.BooleanField(default=False)
    response=models.CharField(max_length=200)
    score=models.IntegerField(blank=True)
    start_time = models.DateTimeField(auto_now_add=True)
    # end_time = models.DateTimeField(null=False)
    def __str__(self):
        return f"{self.user} scored {self.score}"

class Questions_models(models.Model):
    Question=models.ImageField(null=True,blank=True ,upload_to="images/")
    def __str__(self):
        return f"{self.Question}"

class Payment(models.Model):
    User_id=models.ForeignKey(User,related_name="buyer",blank=False,on_delete=models.CASCADE)
    Amount=models.CharField(blank=False,max_length=256)
    Payment_status=models.BooleanField(default=False)
    razorpay_order_id=models.CharField(max_length=500,blank=True,null=True)
    razorpay_payment_id=models.CharField(max_length=500,blank=True,null=True)
    razorpay_signature=models.CharField(max_length=500,blank=True,null=True)
    def __str__(self):
        return f"{self.User_id} {self.Payment_status}"
    
class VimeoVideo(models.Model):
    title = models.CharField(max_length=200)
    description=models.CharField(max_length=500)
    video=EmbedVideoField()

from django.utils import timezone

class contact_us_det(models.Model):
    name=models.CharField(max_length=256)
    email=models.CharField(max_length=256)
    phone_number=models.CharField(max_length=256)
    class_st=models.CharField(max_length=256)
    def __str__(self):
        return f"{self.name} {self.phone_number}"

# class Test(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     start_time = models.DateTimeField(default=timezone.now)
#     end_time = models.DateTimeField()