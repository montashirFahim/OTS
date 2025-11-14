# from django.urls import path
# from . import views
# app_name = 'OTS'

# urlpatterns = [
#     path('', views.welcome),
#     path('new-candidate/', views.candidateRegistrationFrom, name='registrationForm'),
#     path('store-candidate/', views.candidateRegistration, name='storeCandidate'),
#     path('login/', views.loginView, name='login'),
#     path('home/', views.candidateHome),
#     path('test-paper/', views.testPaper),
#     path('calculate-result/', views.calculateTestResult),
#     path('test-history/', views.testResultHistory),
#     path('result/', views.showTestResult),
#     path('logout/', views.logoutView),
# ]

from django.urls import path
from . import views

app_name = 'OTS'

urlpatterns = [
    path('', views.welcome),
    path('new-candidate/', views.candidateRegistrationFrom, name='registrationForm'),
    path('store-candidate/', views.candidateRegistration, name='storeCandidate'),
    path('login/', views.loginView, name='login'),
    path('home/', views.candidateHome, name='Home'),
    path('test-paper/', views.testPaper, name = 'testpaper'),
    path('calculate-result/', views.calculateTestResult, name='calculateTest'),
    path('test-history/', views.testResultHistory, name='testHistory'),
    path('result/', views.showTestResult),
    path('logout/', views.logoutView, name='logout'),
]

