from rest_framework import generics, permissions
from .models import Employee
from .serializers import EmployeeSerializer, UserSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from .permissions import IsManagerOrAdmin,IsSelfOrAdmin


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

class EmployeeListCreateAPIView(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class EmployeeDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class MyProfileView(APIView):
    def get(self, request):
        user = request.user
        return Response(UserSerializer(user).data)
    
class EmployeeListCreateAPIView(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsManagerOrAdmin]

class EmployeeDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsSelfOrAdmin]

