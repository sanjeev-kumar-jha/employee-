from django.urls import path
from .views import RegisterUserAPIView, EmployeeListCreateAPIView, EmployeeDetailAPIView, MyProfileView

urlpatterns = [
    path('register/', RegisterUserAPIView.as_view(), name='register'),
    path('employees/', EmployeeListCreateAPIView.as_view(), name='employees'),
    path('employees/<int:pk>/', EmployeeDetailAPIView.as_view(), name='employee-detail'),
    path('me/', MyProfileView.as_view(), name='my-profile'),
]
