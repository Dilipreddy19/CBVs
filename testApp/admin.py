from django.contrib import admin
from testApp.models import Company
# Register your models here.
class CompanyAdmin(admin.ModelAdmin):
    list_display=['name','email','address','city']
admin.site.register(Company,CompanyAdmin)