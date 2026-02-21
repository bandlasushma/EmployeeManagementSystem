from django.contrib import admin 
from application1.models import Employees 
class Employees_Admin(admin.ModelAdmin):
    list_display=['First_Name','Last_Name','Username','P1','P2','Mobile_Number','Email']
admin.site.register(Employees,Employees_Admin)



