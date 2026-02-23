from django.db import models
from django.utils import timezone
from datetime import timedelta


class Table(models.Model):
    number = models.PositiveIntegerField(unique=True)

    def __str__(self):
        return f"Stůl {self.number}"


class Drink(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Type(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class DrinkType(models.Model):
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE, related_name="types")
    type = models.ForeignKey(Type, on_delete=models.CASCADE, related_name="drink_types")

    def __str__(self):
        return f"{self.drink.name} – {self.type.name}"


class Order(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Nová"
        ACCEPTED = "accepted", "Přijatá"
        REJECTED = "rejected", "Odmítnutá"
        COMPLETED = "completed", "Dokončená"
        MISSED = "missed", "Propáslá"
        FAILED = "failed", "Nestihnutá"

    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE)
    drink_type = models.ForeignKey(DrinkType, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100, blank=True)
    

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)

    created_at = models.DateTimeField(default=timezone.now)
    accepted_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def update_status_by_time(self):
        now = timezone.now()

        if self.status == self.Status.NEW and now > self.created_at + timedelta(minutes=10):
            self.status = self.Status.MISSED
        elif self.status == self.Status.ACCEPTED and now > self.accepted_at + timedelta(minutes=15):
            self.status = self.Status.FAILED


    def accept_order(self):
        if self.status == self.Status.NEW:
            self.status = self.Status.ACCEPTED
            self.accepted_at = timezone.now()

    def reject_order(self):
        if self.status == self.Status.NEW:
            self.status = self.Status.REJECTED

    def complete_order(self):
        if self.status == self.Status.ACCEPTED:
            self.status = self.Status.COMPLETED
            self.completed_at = timezone.now()

    def __str__(self):
        return f"{self.table} – {self.drink} ({self.get_status_display()})"
