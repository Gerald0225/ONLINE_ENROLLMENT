from django.urls import path
from . import views

urlpatterns = [
    path('contacts/', views.contact_list, name='contact_list'),
    path('courses/', views.course_list, name='course_list'),
    path('payments/', views.payment_list, name='payment_list'),
    path('students/', views.student_list, name='student_list'),
    path('subjects/', views.subject_list, name='subject_list'),

    path('contacts/add/', views.add_contact, name='add_contact'),
    path('contacts/edit/<int:student_>/', views.edit_contact, name='edit_contact'),

    path('courses/add/', views.add_course, name='add_course'),
    path('courses/edit/<int:pk>/', views.edit_course, name='edit_course'),

    path('payments/add/', views.add_payment, name='add_payment'),
    path('payments/edit/<int:pk>/', views.edit_payment, name='edit_payment'),

    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:pk>/', views.edit_student, name='edit_student'),

    path('subjects/add/', views.add_subject, name='add_subject'),
    path('subjects/edit/<int:pk>/', views.edit_subject, name='edit_subject'),

    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path("profile/settings/", views.profile_settings, name="profile_settings"),
]
