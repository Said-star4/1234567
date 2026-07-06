from django.core.cache import cache
from rest_framework import generics

from .models import User
from .serializers import UserSerializer, RegisterSerializer


class UsersView(generics.ListAPIView):

    serializer_class = UserSerializer

    def get_queryset(self):
        users = cache.get("users:all")

        if users is None:
            users = list(User.objects.all())
            cache.set("users:all", users, timeout=600)

        return users


class RegisterView(generics.CreateAPIView):

    serializer_class = RegisterSerializer

    def perform_create(self, serializer):
        serializer.save()

        cache.delete("users:all")
