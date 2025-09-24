from datetime import timedelta, timezone
from django.utils import timezone
import json
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
import razorpay
from .models import User, contact_us_det,Batch,Post,Test,Test_name,Ques_test_add,Results_Answe,check_if_user_given,Questions_models,Payment
from django.contrib.auth import logout
from django.contrib.auth import get_user_model
from django.core.exceptions import ObjectDoesNotExist
from rest_framework.decorators import api_view
from django.contrib.auth.hashers import make_password
from django.conf import settings
from django.contrib.auth import authenticate, login
from .helpers import send_otp_to_phone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from twilio.rest import Client
from django.conf import settings
User = get_user_model()


# Create your views here.
def index(request):
    try:
        curr=request.user
        batc_user=User.objects.get(username=curr)
        print(batc_user.batch)
        CUET_Check=(str(batc_user.batch)=="CUET")
        print(CUET_Check)
        return render(request,"KWMC/index.html",{"CUET_Check":CUET_Check})
    except:
        return render(request,"KWMC/index.html")

def view_post(request):
    current_user=request.user
    user_batc=current_user.batch
    post=Post.objects.filter(batch=user_batc)
    return render(request,"KWMC/PostView.html",{"user":current_user,"user_batch":user_batc,"post":post})

def policy(request):
    return render(request,"KWMC/Terms.html")


def register(request):
    if request.method=="POST":
        # username1 = 
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmpassword')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        batch1 = request.POST.get('Batch')
        batch = Batch.objects.get(code=batch1)
        hello=User.objects.filter(username=username)
        hashed_password=make_password(password)
        if hello.exists():
            print("User")
            return render(request,"KWMC/register.html",{"message":"Username already exists"})
        if password == confirmpassword:
            user=User.objects.create(username=username,password=hashed_password,
             email=email, phone_number=phone_number,batch=batch,otp=send_otp_to_phone(phone_number))
            user.save()
            return redirect('verify_otp',username=username)
        else:
            return render(request,"KWMC/register.html",{"message":"passwords don't match"})    
    else:
        return render(request,"KWMC/register.html")

def verify_otp(request, username):
    user_name = username
    user_obj = User.objects.get(username=user_name)
    print(user_obj)
    print("is this null", user_name)
    if request.method == 'POST':
        otp = request.POST.get('otp')
        try:
            user_obj = User.objects.get(username=user_name)
            print(user_obj)
            if user_obj.otp == otp:
                user_obj.is_phone_verified = True
                user_obj.save()  # Save the updated user object
                return redirect('succeess_account')
            else:
                return redirect('register')
        except User.DoesNotExist:
            return redirect('register')
    else:
        return render(request, "KWMC/sendotp.html",{"username":user_name})

def success_account(request):
    return render(request,"KWMC/success.html")

def send_otp(request):
    if request.method == 'POST':
        username=username
        password=password
        email=email
        phone_number=phone_number
        batch=batch
        otp = request.POST['otp']
        print(otp)
        return redirect('index')
    else:
        username=username
        password=password
        email=email
        phone_number=phone_number
        batch=batch
        print(username,password,email,phone_number,batch)
        return render(request,"KWMC/sendotp.html")


def user_login(request):
    if request.method == 'POST':
        username1 = request.POST['username']
        password1= request.POST['password']
        user = authenticate(request,username=username1, password=password1)
        print(user)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            return render(request, 'KWMC/login.html', {'error': 'Invalid username or password'})
    else:
        return render(request, 'KWMC/login.html')
    
def results(request):
    return render(request,"KWMC/results.html")

def user_logout(request):
    logout(request)
    return redirect('index')

def books(request):
    return render(request,'KWMC/book.html')

def ebooks(request):
    return render(request,'KWMC/ebook.html')

def contact_us(request):
    if request.method=="POST":
        name=request.POST['Name']
        email=request.POST['email']
        phonenumber=request.POST['Phone Number']
        class_st=request.POST['Class']
        print(name,email,phonenumber,class_st)
        std_details=contact_us_det(name=name,email=email,phone_number=phonenumber,class_st=class_st)
        std_details.save()
        return render(request,"KWMC/index.html")
    else:
        return render(request,"KWMC/contactus.html")

def add_user_to_batch(sender, instance, created, **kwargs):
    if created and instance.batch is None:
        # Automatically add the user to the appropriate batch based on their code
        try:
            batch = Batch.objects.get(code=instance.code)
        except Batch.DoesNotExist:
            batch = None
        
        instance.batch = batch
        instance.save()


def dispaly_acc(request,batch):
    batchcode=batch
    print(batchcode)
    disp=[]
    batch = Batch.objects.get(code=batchcode)
    users=User.objects.all()
    for user in users:
            if(user.batch==batch):
                print(user)
                disp.append(user)
    return render(request,"KWMC/users.html",{"users":disp})

def payment(request):
    payments=Payment.objects.all()
    return render(request,"KWMC/Payment_verify.html",{"payment":payments})

@login_required
def samplepaper(request):
    return render(request,"KWMC/SamplePaper.html")

def super_user(request):
    batches=Batch.objects.all()
    return render(request,"KWMC/superuser.html",{'batches':batches})

def approve(request,user_app):
    username=user_app
    user_=User.objects.get(username=username)
    batch=user_.batch
    print(user_.batch)
    user_.is_approved=True
    user_.save()
    batch_instance = Batch.objects.get(code=batch)
    batch_instance.users.add(user_)
    # add_batch=Batch(users=user_,code=batch)
    # add_batch.save()
    print(user_.is_approved)
    return redirect('super_user')



def make_answer_visible(request,test):
    user__=request.user
    super_test=user__.is_superuser
    test_name=Test_name.objects.get(title=test)
    Test_ex=Test.objects.get(test=test_name)
    test_testing=check_if_user_given.objects.filter(test=Test_ex)
 
    test_testing.update(is_visible=True)
    return redirect('User_test')

def make_answer_invisible(request,test):
    user__=request.user
    super_test=user__.is_superuser
    test_name=Test_name.objects.get(title=test)
    Test_ex=Test.objects.get(test=test_name)
    test_testing=check_if_user_given.objects.filter(test=Test_ex)
    test_testing.update(is_visible=False)
    return redirect('User_test')

def allow_submit(request):
    pass

def delete(request,user_del):
    user_=User.objects.get(username=user_del)
    print(user_)
    user_.delete()
    print(user_)
    return redirect('super_user')


def new_post(request):
    if request.method=="POST":
        title=request.POST.get("Title")
        print(title)
        description=request.POST.get("description")
        print(description)
        batch=request.POST.get("Batch")
        batchhh=Batch.objects.get(code=batch)
        print(batchhh)
        new_Post=Post(title=title,description=description,batch=batchhh)
        print(new_Post)
        new_Post.save()
        return render(request,"KWMC/post.html")
    else:
        return render(request,"KWMC/post.html")
    

def addTest(request):
    return render(request,"KWMC/addTest.html")


from itertools import zip_longest
def view_students(request,Test1,Batch1):
    batch_=Batch.objects.get(code=Batch1)
    test__name=Test_name.objects.get(title=Test1)
    test=Test.objects.get(test=test__name)
    user_given_test_check=check_if_user_given.objects.filter(test=test)
    user_all=User.objects.filter(batch=batch_)
    batch_list=[]
    test_given_=[]
    not_given_students=[]
    given_test=[]
    for i in user_given_test_check:
        given_test.append(i)
        print("i.user.username")
        print(i.score)
    for i in user_given_test_check:
        test_given_.append(i.user.username)
        print(i.user.username)
        print(i.user)
    for i in user_all:
        batch_list.append(i.username)
        print(i.username)
        
    for student in batch_list:
        if student not in test_given_:
            not_given_students.append(student)
    print("Not perfor",not_given_students)
    return render(request,"KWMC/not_given.html",{"List":not_given_students,"test_given_":test_given_,"given_test":given_test})

def CUET_app(request):
    return render(request,"KWMC/CUET_app.html")

def getQuestion(request,number,batch,title,Duration):
    if request.method == 'POST':
        start_time=request.POST["start_time"]
        end_time=request.POST["end_time"]
        
        print(start_time,end_time)
        Answer__=[]
        Questions=[]
        title=title
        Duration=Duration
        batch1=Batch.objects.get(code=batch)
        hello= Test_name(title=title,batch=batch1,duration=Duration,start_time=start_time,end_time=end_time)
        for i in range(1,number+1):
            question_key = f'question{i}'
            answer_key= f'answer_{i}'
            Ques=request.FILES.get(question_key).name
            print("Ques",Ques)
            Ans=request.POST.get(answer_key)
            Ques123=request.FILES.get(question_key)
            Question_for_models=Questions_models(Question=Ques123)
            Question_for_models.save()
            Questions.append({"Question":Ques})
            Answer__.append({"Answer":Ans})
        files=request.FILES.getlist("image")   
        print("files",files) 
        Ans_Str=json.dumps(Answer__)
        Ques_Str=json.dumps(Questions)
        print(Ques_Str,Ans_Str)  
        hello.save()
        add_question=Test(test=hello,Answer=Ans_Str,Question=Ques_Str)
        add_question.save()
        print(batch1,title)
        return render(request,"KWMC/index.html")




def numberofQuestions(request):
    if request.method=='POST':
        number=int(request.POST.get("Question",0))
        Batch1=request.POST["Batch"]
        Title=request.POST["Title"]
        Duration=request.POST["Duration"]

        batch=Batch.objects.get(code=Batch1)
        print(batch)
        list=[]
        for i in range(1,number+1):
            list.append(i)
        return render(request,"KWMC/addQuestion.html",{"number":list,"int_number":number,'batch':batch,"Title":Title,"Duration":Duration})
    else:
        return render(request,"KWMC/question.html")
    


def display_test(request,test_name,batch):
    batch=batch
    test_name=test_name
    batch1=Batch.objects.get(code=batch)
    # all_question=Test.objects.all()
    test_name=Test_name.objects.filter(title=test_name,batch=batch1)
    

    # all_questionsss=test_name.key
    question=Test_name.objects.filter(batch=batch1)
    List1=[]
    for i in range(1,len(test_name)+1):
        List1.append(i)
    print(len(test_name))
    return render(request,"KWMC/questionAnswer.html",{"batch":batch,"test_name":test_name,"question":question,"list_len":List1})

# def ebooks11(request):
#     return render(request,"KWMC/ebook11.html")
@login_required
def ebooks12(request):
    media_root = settings.MEDIA_ROOT
    folder_path = 'Chapter_Images/'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
    
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/ebook12.html', {'file_list': file_list})
# E:\Navneet_Git\Navneet\BackendKishore\media\Chapter_Images\ch-3(MCQ)
import os
@login_required
def ebooks11_chapter1(request):
    media_root = settings.MEDIA_ROOT
    folder_path = 'Chapter_Images/ch-3(MCQ)/'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
    
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/Class11Chapter1.html', {'file_list': file_list})

def ebooks11(request):
    media_root = settings.MEDIA_ROOT
    folder_path = 'CUET11/'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
    
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/ebook11.html', {'file_list': file_list})

def CUET12(request):
    media_root = settings.MEDIA_ROOT
    folder_path = 'CUET12/'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
    
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/SamplePaper_12.html', {'file_list': file_list})

def get_page_number(file_name):
    return int(file_name.split('-')[-1].split('.')[0])



def CUET11(request):
    media_root = settings.MEDIA_ROOT
    folder_path = 'CUET11/'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
        
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/Sample_Paper11.html', {'file_list': file_list,'subdir':folder_path})


@login_required
def inside_book_Sample_Paper_Class12(request,chapter):
    media_root = settings.MEDIA_ROOT
    folder_path = chapter  # Your subdirectory within MEDIA_ROOT
    subdirectory = 'CUET12'
    full_path = os.path.join(media_root,subdirectory,folder_path)
    full_path = os.path.normpath(full_path)
    file_list = os.listdir(full_path)
    sorted_file_names = sorted(file_list, key=get_page_number)
    print(sorted_file_names)

    return render(request, 'KWMC/Class12Sample_Paper.html', {'file_list': file_list,'folder_path':folder_path})



@login_required
def inside_book_Sample_Paper(request,chapter):
    media_root = settings.MEDIA_ROOT
    folder_path = chapter  # Your subdirectory within MEDIA_ROOT
    subdirectory = 'CUET11'
    full_path = os.path.join(media_root,subdirectory,folder_path)
    full_path = os.path.normpath(full_path)
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/Class11Sample_Paper.html', {'file_list': file_list,'folder_path':folder_path})




def ebooks11Sub(request):
    media_root = settings.MEDIA_ROOT
    folder_path = 'Chapter11/'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
    
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/ebook11.html', {'file_list': file_list})

def eBooks12Sub(request,cha):
    media_root = settings.MEDIA_ROOT
    folder_path = 'Class12obj/'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
    
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/Class12Chapter1.html', {'file_list': file_list})

@login_required
def inside_book_12(request,chapter):
    media_root = settings.MEDIA_ROOT
    folder_path = chapter  # Your subdirectory within MEDIA_ROOT
    subdirectory = 'Class12obj'
    full_path = os.path.join(media_root,subdirectory,folder_path)
    full_path = os.path.normpath(full_path)
    file_list = os.listdir(full_path)
    return render(request, 'KWMC/Class12Chapter1.html', {'file_list': file_list,'folder_path':folder_path})


@login_required
def inside_book(request, chapter):
    import re
    media_root = settings.MEDIA_ROOT
    folder_path = chapter  # Your subdirectory within MEDIA_ROOT
    subdirectory = 'Chapter_Images'
    full_path = os.path.join(media_root, subdirectory, folder_path)
    full_path = os.path.normpath(full_path)
    file_list = os.listdir(full_path)
    subdirectory1 = 'Class12obj'
    full_path1 = os.path.join(media_root, subdirectory1, folder_path)
    full_path1 = os.path.normpath(full_path1)
    file_list1 = os.listdir(full_path1)
    
    # Define a function to extract the numeric part of the file name
    def extract_number(file_name):
        match = re.search(r'\d+', file_name)
        if match:
            return int(match.group())
        else:
            return float('inf')  # If no number found, treat it as infinity
    
    # Sort the file list based on the extracted numeric part of the file names
    file_list.sort(key=extract_number)
    
    return render(request, 'KWMC/Class12Chapter1.html', {'file_list': file_list,'file_list1': file_list1, 'folder_path': folder_path,})

def user_give_test(request):
    curr_user = request.user
    super_test = curr_user.is_superuser

    if super_test:
        if request.method == 'POST':
            batch_id = request.POST.get('batch_id')  # Assuming you have a form field with name 'batch_id'
            try:
                curr_user1 = Batch.objects.get(id=batch_id)
                message = "ACCOUNT APPROVAL"
            except Batch.DoesNotExist:
                curr_user1 = None
                message = "Invalid Batch ID. ACCOUNT UNDER APPROVAL"
        else:
            # If it's a GET request, render a form for superusers to choose a batch
            batches = Batch.objects.all()
            return render(request, "KWMC/choose_batch.html", {"batches": batches})

    else:
        # If the user is not a superuser, proceed with the existing logic
        try:
            curr_user1 = Batch.objects.get(users=curr_user)
            message = "ACCOUNT APPROVAL"
        except Batch.DoesNotExist:
            curr_user1 = None
            message = "ACCOUNT UNDER APPROVAL"

    test = Test_name.objects.filter(batch=curr_user1)
    duration = 2
    return render(request, "KWMC/display.html", {"test": test, "batch": curr_user1, "duration": duration, "super_test": super_test, "message": message})
import re

def clean_string(input_string):
    # Remove square brackets and their content using regex
    cleaned_string = re.sub(r'\[[^\]]*\]', '', input_string)
    
    # Remove empty strings by splitting the string and joining non-empty parts
    cleaned_string = ' '.join(filter(None, cleaned_string.split()))
    
    return cleaned_string

def start_test(request,batch,test,duration):

    end_time = timezone.now() + timezone.timedelta(minutes=15)
    username_check=request.user
    print(request.user)
    get_user=User.objects.get(username=request.user)
    print(get_user.is_superuser,"!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    my_user=Batch.objects.get(user=get_user)
    print("Get User" ,my_user)
    # get Batch details using batch feild 
    batchhhh=batch
    testttt=test
    get_batch=Batch.objects.get(code=test)
    b="SV11"
    print("get_batch",get_batch.code=="SV11")
    print("user_batcjh",)
    test_name=Test_name.objects.get(title=batch)
    test11=Test.objects.get(test=test_name)
    reponse=test11.allow_response
    print()
    print(Ques_test_add.objects.filter(project=test11))
    print("testt",test11)
    # print("testt",test_name)
    question_to_display=Questions_models.objects.all()
    print("******")
    print(test11.Question)
    print(question_to_display)
    print("******")
    test11.Answer = test11.Answer.replace("\'", "\"")
    Ans_hii=json.loads(test11.Answer)
    abcd=[]
    for i in Ans_hii:
        abcd.append(i['Answer'])
    print(abcd)
    print()
    imgaaa=[]
    aaaaa=[]
    
    Ques_hii=json.loads(test11.Question)
    for abc in Ques_hii:

        #     if(abc==defdj):
        #         print("hello")
        imgaaa.append(abc['Question'])
    modified_image_list = ['images/' + item for item in imgaaa]
    print("abeee yrrrr",modified_image_list)
    helloworld_lets_test=Questions_models.objects.filter(Question=modified_image_list)
    print(helloworld_lets_test)
    print("aaaa",aaaaa)

    print("ihmakan",imgaaa)
    # print("Question in this",Ques_hii['Question'])
    ddd=[]
    eee=[]
    for ccc in question_to_display:
        object_tostr=str(ccc)
        ddd.append(object_tostr)
    for aaa in ddd:
        for bbb in modified_image_list:
            # print('a',(aaa))
            # print('b',(bbb))
            # print((aaa==bbb))
            if str(aaa.lower().strip()) == str(bbb.lower().strip()):
                print("Kuch to match hua")
                eee.append(aaa.strip())
    print(eee)
    ff=[]
    question_to_display=Questions_models.objects.all()
    final1=Questions_models.objects.filter(Question=eee)
    for item in eee:
        final=Questions_models.objects.filter(Question=item)
        if final not in ff:
            ff.append(final) # type: ignore
    print("ssssssssss",ff)
    image_list=[]
    for q in ff:
        for obj in q:
            if obj.Question not in image_list:
                image_list.append(obj.Question)
    print("dnxasnk",image_list)
    print(final1)
    adjusted_time = timezone.now()
    time_difference = timedelta(hours=5, minutes=30)
    current_time = adjusted_time + time_difference
    
    print(current_time)

    end_time=test_name.end_time
    print(end_time)
    start_time=test_name.start_time
    print(start_time)
    start_test_value=(current_time==start_time)
    end_test_value=(current_time==end_time)
    if start_time <= current_time <= end_time:
        status1 = "True"
    elif current_time < start_time:
        status1 = "False"
    else:
        status1 = "False"
    print(status1)
    print(start_test_value)
    print("current",current_time,"end",end_time,"start",start_time)
    media_root = settings.MEDIA_ROOT
    folder_path = 'images'  # Your subdirectory within MEDIA_ROOT
    full_path = os.path.join(media_root, folder_path)
    files_to_check=imgaaa
    file_list = os.listdir(full_path)
    im="images/Sets_Test_11_5.png"
    present_files = [file for file in files_to_check if file in file_list]
    modified_image_list1 = ['images/' + item for item in present_files]
    print(modified_image_list1)
    images = Questions_models.objects.filter(Question=modified_image_list1)
    print(images,present_files,"aaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
    images_test = Questions_models.objects.filter(Question=im)
    print(images_test,"aaaaaaaaaaaaaaaaaaaaaaaaaaaaa")

    try:  
        check_paper_given_by_user=check_if_user_given.objects.get(user=get_user,test=test11)
        # end_time == timezone.now()
        score1=check_paper_given_by_user.score
        response=check_paper_given_by_user.response
        print(end_time >= timezone.now())
        if end_time <= timezone.now():
            is_visible=True
        else:
            is_visible=False
        if get_batch.code=="EXT23":
            is_visible=True
        print(is_visible)
        cleaned_string = response.replace('[', '').replace(']', '').replace("'", '').replace(",", '').replace(" ", '')

        print("********")
        print("********")
        result = clean_string(response)
        print("testtt",cleaned_string) 
        zipped_lists = zip(image_list, cleaned_string)
        print("helloWorld",zipped_lists)
        batch_123=Batch.objects.get(user=get_user)
        print("#########" ,batch_123)
        if(check_paper_given_by_user.is_given==True):
            return render(request,"KWMC/score.html",{"Message":"You have already given this test","Score":score1,"lets":image_list,"Response":response,"zipped_lists":zipped_lists,"is_visible":is_visible,"end_time":end_time})
        if(request.user.is_superuser==True):
            return render(request,"KWMC/score.html",{"lets":image_list,"Response":response,"zipped_lists":zipped_lists,"is_visible":is_visible,"end_time":end_time})
 
    except ObjectDoesNotExist:
        if request.method=="POST":
            check_if_user_given.end_time=timezone.now
            END=check_if_user_given.end_time
            response_ans=[]
            print(len(Ques_hii)+1)
            for i in range(1,len(Ques_hii)+1):
                reesss=f'response{i}'
                res=request.POST.get(reesss)
                response_ans.append(res)
            print("******")
            print(response_ans)
            print(abcd)
            print("******")
            print("******")
            score=0
            for i in range(0,len(Ques_hii)):
                if (abcd[i]==response_ans[i]):
                    print("Its working")
                    score+=5
                elif (response_ans[i]=="n"):
                    score+=0
                else:
                    score-=1
            print(score)
            question_to_display=Questions_models.objects.all()
            print("jek",question_to_display)
            Update_test_given=check_if_user_given(test=test11,user=get_user,is_given=True,score=score,response=response_ans) # type: ignore
            Update_test_given.save()
            return render(request,"KWMC/index.html" )

              
        else:    
                print("nsajkbjkaxb",status1)
                return render(request,"KWMC/Test.html",{"get_user":username_check,"test":test11,"file_list":file_list,"files_to_check":files_to_check,"question_to_display":imgaaa,"Ques":Ques_hii,"Ans":Ans_hii,"batch":batchhhh,"Test": testttt,"tester":ff,"tester2":eee,"jek":question_to_display,"lets":image_list,"duration":duration,"response":reponse,"end_test_value":end_test_value,"start_test_value":start_test_value,"Status":status1,"Worki":status1,"is_visible":"Test"})

def allow_request(request,test):
    print("hello")
    user__=request.user
    super_test=user__.is_superuser
    test_name=Test_name.objects.get(title=test)
    Test_ex=Test.objects.get(test=test_name)
    test_testing=check_if_user_given.objects.filter(test=Test_ex)
    print(Test_ex.allow_response)
    Test_ex.allow_response=True
    Test_ex.save()
    return redirect('User_test')
    #chhnage value from true/false
    


def block_request(request,test):
    user__=request.user
    super_test=user__.is_superuser
    test_name=Test_name.objects.get(title=test)
    Test_ex=Test.objects.get(test=test_name)
    test_testing=check_if_user_given.objects.filter(test=Test_ex)
    print(Test_ex.allow_response)
    Test_ex.allow_response=False
    Test_ex.save()
    return redirect('User_test')



# this is for taking payments
import logging

logger = logging.getLogger(__name__)

# def some_view(request):
 
razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))
@login_required
def buy_cuet_course(request):
    logger.debug("Entering some_view")
    user=request.user
    razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))
    print("yaha aa gaya")
    if request.method == "POST":
            print("jhcdsbdcjsbjsbcjdsbcjsdcds************")
            Payment_user = Payment(User_id=user, Amount="100")
            Payment_user.save()

            # Create Razorpay Order
            # amount_in_paise = int(float(100.0) * 100)  # Razorpay requires the amount in paise
            razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))
            payment_order=razorpay_client.order.create(dict(amount=order_amount,currency=order_currency,payment_capture=1))
            payment_order_id=payment_order['id']

            # razorpay_order = razorpay_client.order.create({'amount': amount_in_paise, 'currency': 'INR','payment_capture':1})
            # order_id = razorpay_order['id']
            # print(razorpay_order)
            Payment_user.razorpay_order_id=payment_order_id
            Payment_user.save()
            return render(request,"KWMC/index.html")
    else:
        print("yaha bhi aa gaya")

        order_amount=10000
        order_currency="INR"
        payment_order=razorpay_client.order.create(dict(amount=order_amount,currency=order_currency,payment_capture=1))
        payment_order_id=payment_order['id']
        context={
                'amount':1000,'api_key':settings.RAZORPAY_API_KEY,'order_id':payment_order_id
            }
        try:
            check_payment=Payment.objects.get(User_id=request.user)
            print("yaha bhi syd aa gaya")
            
            if check_payment.Payment_status == True:
                return render(request, "KWMC/CUET_app.html",{"user":user})
            else:
                print("Hello")
                return render(request, "KWMC/pay.html",context)   
        # print(check_payment.Payment_status)
        except ObjectDoesNotExist:
                print("H1")
                return render(request, "KWMC/pay.html",context)

def payment_success(request):
    curr_user=request.user
    payment_id = request.GET.get('payment_id')
    payment_record = Payment(razorpay_payment_id=payment_id,Payment_status = True,Amount="1000",User_id=curr_user)
    payment_record.save()
    curr=User.objects.get(username=curr_user)
    curr.is_approved=True
    curr.save()
    return render(request,"KWMC/index.html")



@login_required(login_url='login_view')
def buy(request):
    user=request.user
    if request.method == "POST":
            
            Payment_user = Payment(User_id=user, Amount="100")
            Payment_user.save()

            # Create Razorpay Order
            amount_in_paise = int(float(100.0) * 100)  # Razorpay requires the amount in paise
            razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))
            razorpay_order = razorpay_client.order.create({'amount': amount_in_paise, 'currency': 'INR','payment_capture':1})
            order_id = razorpay_order['id']
            print(razorpay_order)
            Payment_user.razorpay_order_id=order_id
            Payment_user.save()
            return JsonResponse({'order_id': order_id})
    
    else:
        try:
            check_payment=Payment.objects.get(User_id=request.user)
            if check_payment.Payment_status == True:
                return render(request, "KWMC/index.html")
            else:
                return render(request, "KWMC/Payment.html")   
        # print(check_payment.Payment_status)
        except ObjectDoesNotExist:
                return render(request, "KWMC/Payment.html")
    
from .models import Payment


def success(request):
    order_id=request.GET.get('order_id')
    cart=Payment.objects.get(razorpay_order_id=order_id)
    cart.Payment_status=True
    cart.save()
    return HttpResponse("Success")

from .models import VimeoVideo

def about(request):
    return render(request,"KwMC/about.html")


def video_list(request):
    videos = VimeoVideo.objects.all()
    return render(request, 'KWMC/video_list.html', {'videos': videos})


def Class_11(request):
    user=request.user
    return render(request,"KWMC/Free_11.html",{"user":user})
    

def Class_12(request):
    user=request.user
    return render(request,"KWMC/Free_12.html",{"user":user})

def CUET(request):
    user=request.user
    return render(request,"KWMC/Free_CUET.html",{"user":user})