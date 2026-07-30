from django.urls import path

from . import views

urlpatterns = [
    path("", views.bosh_sahifa, name="bosh_sahifa"),
    path("sekin/<int:hayvon_id>/", views.sekin_ovqat, name="sekin"),
    path("tez/<int:hayvon_id>/", views.tez_ovqat, name="tez"),      # ← yangi
    path("holat/", views.hayvonlar_holati, name="holat"),           # ← yangi
]