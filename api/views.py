from rest_framework import viewsets, permissions
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer, RegisterSerializer


# ------------------ TASK VIEWSET ------------------
class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ------------------ SIGNUP ------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered successfully"})
    
    return Response(serializer.errors, status=400)


# ------------------ LOGIN ------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    data = request.data

    user = authenticate(
        username=data.get("username"),
        password=data.get("password")
    )

    if user is None:
        return Response({"error": "Invalid credentials"}, status=400)

    refresh = RefreshToken.for_user(user)

    return Response({
        "message": "Login successful",
        "access": str(refresh.access_token),
        "refresh": str(refresh)
    })


# ------------------ GET PROFILE ------------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_profile(request):
    user = request.user
    return Response({
        "username": user.username,
        "email": user.email
    })


# ------------------ UPDATE PROFILE ------------------
@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    user = request.user
    data = request.data

    if "username" in data:
        user.username = data["username"]

    if "email" in data:
        user.email = data["email"]

    if "password" in data and data["password"]:
        user.set_password(data["password"])

    user.save()

    return Response({"message": "Profile updated successfully"})
