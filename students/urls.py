from django.urls import path
from . import views
urlpatterns = [
    path('profile/', views.index, name='index'),
    path('list/', views.student_list, name='student_list'),
    path('results/', views.student_result, name='student_result'),
    path('request_check/', views.request_check, name='request_check'),
    path('pass_fail/', views.pass_fail,name='pass_fail'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/',views.user_logout,name='logout'),

    path('test/',views.TestView.as_view(),name='test'),
    path('about-cbv/', views.AboutView.as_view(), name='about_cbv'),
    path('students-cbv/', views.StudentListView.as_view(), name='students_cbv'),
    path('student/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),

    path('student-create/', views.StudentCreateView.as_view(), name='student_create'),
    path('student-update/<int:pk>/', views.StudentUpdateView.as_view(), name='student_update'),
    path('student-delete/<int:pk>/', views.StudentDeleteView.as_view(), name='student_delete')
]