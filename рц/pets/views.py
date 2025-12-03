from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Pet
from .serializers import PetSerializer

class PetViewSet(viewsets.ModelViewSet):
    queryset = Pet.objects.all().order_by('-created_at')
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def update(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        # allow if owner or admin
        if pet.owner == user or getattr(user, 'role', None) == 'admin':
            return super().update(request, *args, **kwargs)
        return Response({'detail':'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)

    def destroy(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        if pet.owner == user or getattr(user, 'role', None) == 'admin':
            return super().destroy(request, *args, **kwargs)
        return Response({'detail':'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
