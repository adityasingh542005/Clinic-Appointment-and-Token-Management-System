from django.contrib import admin
from .models import *


admin.site.site_header = "Clinic Appointment & Token Management System"
admin.site.site_title = "Clinic Admin Portal"
admin.site.index_title = "Welcome to Clinic Appointment & Token Management System"
admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Schedule)
admin.site.register(Appointment)
admin.site.register(Token)