from django.contrib import admin
from django.urls import path
from pages import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('form1/', views.form_view1, name="form1"),
    path('form2/', views.form_view2, name="form2"),
    path('form3/', views.form_view3, name="form3"),
    path('success/', views.success, name="success"),
]
