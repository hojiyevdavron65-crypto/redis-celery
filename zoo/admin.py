from django.contrib import admin

from .models import Hayvon


@admin.register(Hayvon)
class HayvonAdmin(admin.ModelAdmin):
    list_display = ("emoji", "ism", "ovqat", "holat", "oxirgi_ovqat")