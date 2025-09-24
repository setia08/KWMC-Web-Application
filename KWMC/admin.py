from django.contrib import admin
from .models import User,contact_us_det,Batch,Response,VimeoVideo,Post,Test,Test_name,Ques_test_add,Results_Answe,check_if_user_given,Questions_models,Payment
from import_export.admin import ImportExportModelAdmin
 
admin.site.register(Batch)
admin.site.register(Post)
admin.site.register(Test)
admin.site.register(Test_name)
admin.site.register(Results_Answe)
admin.site.register(check_if_user_given)
admin.site.register(Questions_models)
admin.site.register(Ques_test_add)
admin.site.register(Payment)
admin.site.register(Response)
admin.site.register(contact_us_det)

# admin.site.register(VimeoVideo)

from django.contrib import admin
from embed_video.admin import AdminVideoMixin
from .models import VimeoVideo

@admin.register(User)

class UserAdmin(ImportExportModelAdmin):
    pass

class MyModelAdmin(AdminVideoMixin, admin.ModelAdmin):
    pass

admin.site.register(VimeoVideo, MyModelAdmin)