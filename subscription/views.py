from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Subscription, Plan
from .serializers import SubscriptionSerializer

class SubscriptionListCreateView(generics.ListCreateAPIView):
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return (
            Subscription.objects.filter(user=self.request.user)
            .select_related("plan")
            .prefetch_related("plan__features")
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class SubscriptionUpdateView(generics.UpdateAPIView):
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)


class SubscriptionDeactivateView(generics.UpdateAPIView):
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def update(self, request, *args, **kwargs):
        subscription = self.get_object()
        subscription.is_active = False
        subscription.save()
        return Response({"message": "Subscription deactivated"}, status=status.HTTP_200_OK)
