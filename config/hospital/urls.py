

from django.urls import path
from . import views

urlpatterns = [

    path('', views.login_view, name='login'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('logout/', views.logout_view, name='logout'),

    # Patient Management

    path('patients/', views.patient_list, name='patient_list'),

    path('patients/add/', views.patient_add, name='patient_add'),

    path(
        'patients/edit/<int:pk>/',
        views.patient_edit,
        name='patient_edit'
    ),

    path(
        'patients/delete/<int:pk>/',
        views.patient_delete,
        name='patient_delete'
    ),


# Doctor Management

path('doctors/', views.doctor_list, name='doctor_list'),

path('doctors/add/', views.doctor_add, name='doctor_add'),

path(
    'doctors/edit/<int:pk>/',
    views.doctor_edit,
    name='doctor_edit'
),

path(
    'doctors/delete/<int:pk>/',
    views.doctor_delete,
    name='doctor_delete'
),


path('departments/', views.department_list, name='department_list'),

path('departments/add/', views.department_add, name='department_add'),

path('departments/edit/<int:pk>/', views.department_edit, name='department_edit'),

path('departments/delete/<int:pk>/', views.department_delete, name='department_delete'),

path('appointments/', views.appointment_list, name='appointment_list'),

path('appointments/add/', views.appointment_add, name='appointment_add'),

path('appointments/edit/<int:pk>/', views.appointment_edit, name='appointment_edit'),

path('appointments/delete/<int:pk>/', views.appointment_delete, name='appointment_delete'),

path('prescriptions/', views.prescription_list, name='prescription_list'),

path('prescriptions/add/', views.prescription_add, name='prescription_add'),

path('prescriptions/edit/<int:pk>/', views.prescription_edit, name='prescription_edit'),

path('prescriptions/delete/<int:pk>/', views.prescription_delete, name='prescription_delete'),

path('billing/', views.billing_list, name='billing_list'),

path('billing/add/', views.billing_add, name='billing_add'),

path('billing/edit/<int:pk>/', views.billing_edit, name='billing_edit'),

path('billing/delete/<int:pk>/', views.billing_delete, name='billing_delete'),

path('staff/', views.staff_list, name='staff_list'),

path('staff/add/', views.staff_add, name='staff_add'),

path('staff/edit/<int:pk>/', views.staff_edit, name='staff_edit'),

path('staff/delete/<int:pk>/', views.staff_delete, name='staff_delete'),
]

