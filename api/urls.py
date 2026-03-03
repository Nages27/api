from django.urls import path
from api import views
urlpatterns= [
    # path('prod/',views.prod,name='prod'),
    # path('prod_detail/<int:pk>/',views.prod_detail,name='prod_detail'),
    path('prod/',views.prod.as_view()),
    path('prod_detail/<int:pk>/',views.prod_detail.as_view(), name='prod_detail'),

    ]