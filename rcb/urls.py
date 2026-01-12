from django.urls import path
from rcb.views import vicecaptain
app_name='rcb1'
urlpatterns=[
    path('vicecaptain/',vicecaptain,name='vicecaptain')
]