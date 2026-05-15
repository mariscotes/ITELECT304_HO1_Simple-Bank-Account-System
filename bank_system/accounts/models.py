from django.db import models

class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField(default=0.0)

    def display_info(self):
        """Returns: 'Account of [name] has balance [balance]'"""
        return f"Account of {self.name} has balance {self._balance}"

    def deposit(self, amount):
        """Deposit only if amount > 0"""
        if amount > 0:
            self._balance += amount
            self.save()
            return True
        return False

    def withdraw(self, amount):
        """Withdraw only if amount <= balance and amount > 0"""
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            self.save()
            return True
        return False

    def get_balance(self):
        """Getter for balance"""
        return self._balance

    def set_balance(self, amount):
        """Setter - does not allow negative values"""
        if amount >= 0:
            self._balance = amount
            self.save()
            return True
        return False

    def __str__(self):
        return self.display_info()