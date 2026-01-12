from django.urls import path
from csk.views import vicecaptain
app_name='csk1'
urlpatterns=[
    path('vicecaptain/',vicecaptain,name='vicecaptain')
]
