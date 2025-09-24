from . import views
from django.urls import path
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LoginView





urlpatterns=[
    path("",views.index,name="index"),
    path("register",views.register,name="register"),
    path('login/', views.user_login, name='login_view'),
    path('logout/', views.user_logout, name='logout_view'),
    path('Super/', views.super_user, name='super_user'),
    path('batch1/<str:batch>',views.dispaly_acc,name="batch1"),
    path('approve/<str:user_app>',views.approve,name="approval"),
    path('delete/<str:user_del>',views.delete,name='delete'),
    path("Add_post",views.new_post,name="new_post"),
    path("view_post",views.view_post,name="view_post"),
    path("addtest",views.addTest,name="addTest"),
    # path("add_questions",views.add_questions,name="add_questions"),
    path("numberofQuestions",views.numberofQuestions,name="numberofQuestions"),
    path("getQuestion/<int:number>/<str:batch>/<str:title>/<int:Duration>",views.getQuestion,name="getQuestion"),
    path("DisplayTest/<str:test_name>/<str:batch>",views.display_test,name="display_test"),
    path("Display_User_test",views.user_give_test,name="User_test"),
    path("startTest/<str:batch>/<str:test>/<int:duration>",views.start_test,name="startTest"),
    path("send_otp",views.send_otp,name="send_otp"),
    path("verify_otp/<str:username>/",views.verify_otp,name="verify_otp"),
    path("buy/",views.buy,name="buy"),
    path("payment/",views.Payment,name="payment"),
    path("success/",views.success,name="success"),
    path('videos/', views.video_list, name='video_list'),
    path("make_answer_visible/<str:test>",views.make_answer_visible,name="make_answer_visible"),
    path("make_answer_invisible/<str:test>",views.make_answer_invisible,name="make_answer_invisible"),
    path("allow_reponse/<str:test>",views.allow_request,name="allow_request"),
    path("block_response/<str:test>",views.block_request,name="block_request"),
    path("Class11",views.Class_11,name="Class11"),
    path("Class12",views.Class_12,name="Class12"),
    path("CUET",views.CUET,name="CUET"),
    path("account_success",views.success_account,name="succeess_account"),
    path("contact_us",views.contact_us,name="contact_us"),
    path("books",views.books,name="books"),
    path("results",views.results,name="results"),
    path("view_student/<str:Test1>/<str:Batch1>",views.view_students,name="view_students"),
    path("Payment_verify",views.payment,name="Payment_verify"),
    path("eBooks",views.ebooks,name="eBooks"),
    path("eBooks11",views.ebooks11,name="eBooks11"),
    path("ebooks11Subjective",views.ebooks11Sub,name="ebooks11Sub"),
    path("ebooks12Subjective",views.eBooks12Sub,name="eBooks12Sub"),
    path("Sample_Paper_Class_11",views.CUET11,name="Sample_Paper_Class_11"),
    path("Sample_Paper_Class_12",views.CUET12,name="Sample_Paper_Class_12"),
    path("eBooks12",views.ebooks12,name="eBooks12"),
    path("CUET_Course",views.buy_cuet_course,name="buy_cuet_course"),
    path("ebooks11_chapter1",views.ebooks11_chapter1,name="ebooks11_chapter1"),
    path("SamplePaper",views.samplepaper,name="SamplePaper"),
    path("Class11/<str:chapter>/",views.inside_book,name="Class11_Chapters"),
    path("Class12/<str:chapter>/",views.inside_book_12,name="Class12_Chapters"),
    path("Class11/Sample_Paper/<str:chapter>/",views.inside_book_Sample_Paper,name="Class11_Sample_Paper"),
    path("Class12/Sample_Paper/<str:chapter>/",views.inside_book_Sample_Paper_Class12,name="Class12_Sample_Paper"),
    path("payment_success",views.payment_success,name="payment_success"),
    path('', LoginView.as_view(), name='login'),
    path('about',views.about, name='about'),
    path("Terms&Conditions",views.policy,name="Terms&Conditions")
# inside_book

    # path("login/", auth_views.LoginView.as_view()),
]