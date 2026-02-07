from django.urls import path
from . import views
urlpatterns = [
    path('',views.listdata,name='listdata'),
    path('add/',views.add,name='add'),
    path('addsave/',views.addsave,name='addsave'),
    path('delete/<str:bookid>',views.delete,name='delete'),
    path('edit/<str:bookid>',views.edit,name='edit'),
]