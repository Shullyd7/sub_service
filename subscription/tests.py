from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Plan, Feature, Subscription

class SubscriptionTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="test", password="pass123")
        self.client.login(username="test", password="pass123")

        f1 = Feature.objects.create(name="Unlimited API Access")
        f2 = Feature.objects.create(name="Priority Support")
        self.plan1 = Plan.objects.create(name="Basic Plan")
        self.plan2 = Plan.objects.create(name="Pro Plan")
        self.plan1.features.add(f1)
        self.plan2.features.add(f1, f2)

    def test_create_subscription(self):
        response = self.client.post("/subscriptions/", {"plan_id": self.plan1.id})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Subscription.objects.count(), 1)

    def test_switch_plan(self):
        sub = Subscription.objects.create(user=self.user, plan=self.plan1)
        response = self.client.put(f"/subscriptions/{sub.id}/change/", {"plan_id": self.plan2.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        sub.refresh_from_db()
        self.assertEqual(sub.plan.id, self.plan2.id)

    def test_list_subscriptions_with_nested_data(self):
        sub = Subscription.objects.create(user=self.user, plan=self.plan2)
        response = self.client.get("/subscriptions/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("features", response.data[0]["plan"])
        self.assertEqual(len(response.data[0]["plan"]["features"]), 2)

    def test_deactivate_subscription(self):
        sub = Subscription.objects.create(user=self.user, plan=self.plan1)
        response = self.client.put(f"/subscriptions/{sub.id}/deactivate/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        sub.refresh_from_db()
        self.assertFalse(sub.is_active)
