from django.urls import path
from . import views

urlpatterns=[
    path("get_user/",view=views.Get_user),
    path("post_user/",view=views.req_user),
    path("update_user/<int:id>",view=views.update_user),
    path("delete_user/<int:id>",view=views.delete_user)
]