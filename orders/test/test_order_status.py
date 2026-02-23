from django.test import TestCase
from django.utils import timezone
from datetime import timedelta

from orders.models import Order, Table, Drink, DrinkType, Type

class OrderStatusTest(TestCase):

    def setUp(self):
        self.table = Table.objects.create(number=1)
        self.drink = Drink.objects.create(name="Káva")
        self.type = Type.objects.create(name="Espresso")
        self.drink_type = DrinkType.objects.create(drink=self.drink, type=self.type)

    def test_order_becomes_missed_after_10_minutes(self):
        order = Order.objects.create(
            table=self.table,
            drink=self.drink,
            drink_type=self.drink_type,
            created_at=timezone.now() - timedelta(minutes=11)
        )

        order.update_status_by_time()
        order.save()

        self.assertEqual(order.status, Order.Status.MISSED)

    def test_order_becomes_failed_after_15_minutes_from_accept(self):
        order = Order.objects.create(
            table=self.table,
            drink=self.drink,
            drink_type=self.drink_type,
            status=Order.Status.ACCEPTED,
            accepted_at=timezone.now() - timedelta(minutes=16)
        )

        order.update_status_by_time()
        order.save()

        self.assertEqual(order.status, Order.Status.FAILED)
        
    def test_order_can_be_completed(self):
        order = Order.objects.create(
            table=self.table,
            drink=self.drink,
            drink_type=self.drink_type,
            status=Order.Status.ACCEPTED,
            accepted_at=timezone.now()
        )

        order.complete_order()
        order.save()

        self.assertEqual(order.status, Order.Status.COMPLETED)
        
    def test_rejected_order_never_changes(self):
        order = Order.objects.create(
            table=self.table,
            drink=self.drink,
            drink_type=self.drink_type,
            status=Order.Status.REJECTED,
            created_at=timezone.now() - timedelta(hours=1)
        )

        order.update_status_by_time()
        order.save()

        self.assertEqual(order.status, Order.Status.REJECTED)


