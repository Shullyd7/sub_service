from django.urls import path
from .views import SubscriptionListCreateView, SubscriptionUpdateView, SubscriptionDeactivateView

urlpatterns = [
    path("subscriptions/", SubscriptionListCreateView.as_view(), name="subscription-list-create"),
    path("subscriptions/<int:pk>/change/", SubscriptionUpdateView.as_view(), name="subscription-update"),
    path("subscriptions/<int:pk>/deactivate/", SubscriptionDeactivateView.as_view(), name="subscription-deactivate"),
]
