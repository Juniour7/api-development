from django.shortcuts import render
from rest_framework import permissions, viewsets
from django.contrib.auth.models import Group, User

from .serializers import GroupSerializer, UserSerializer

# Create your views here.
class UserViewSet(viewsets.ModelViewSet):
    """API ENDPOINT THAT ALLOWS USERS TO BE VIEWWED OR EDITIED"""
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

class GroupViewSet(viewsets.ModelViewSet):
    """Api to view the grops"""
    queryset = Group.objects.all().order_by('name')
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]
