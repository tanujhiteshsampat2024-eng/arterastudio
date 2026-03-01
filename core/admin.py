from django.contrib import admin
from .models import Business, MachineCategory, MachineOption, Enquiry

admin.site.register(Business)
admin.site.register(MachineCategory)
admin.site.register(MachineOption)
admin.site.register(Enquiry)