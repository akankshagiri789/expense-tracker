
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from datetime import date

from .models import Expense


class ExpenseTrackerTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='test12345'
        )

        self.client.login(
            username='testuser',
            password='test12345'
        )

        self.expense = Expense.objects.create(
            user=self.user,
            title='Test Expense',
            amount=100,
            category='Food',
            date=date.today(),
            description='Test description'
        )

    def test_expense_list_page(self):
        response = self.client.get(reverse('expense_list'))
        self.assertEqual(response.status_code, 200)

    def test_add_expense_page(self):
        response = self.client.get(reverse('add_expense'))
        self.assertEqual(response.status_code, 200)

    def test_expense_is_created(self):
        self.assertEqual(
            Expense.objects.filter(user=self.user).count(),
            1
        )

    def test_user_sees_only_own_expenses(self):
        another_user = User.objects.create_user(
            username='anotheruser',
            password='test12345'
        )

        Expense.objects.create(
            user=another_user,
            title='Private Expense',
            amount=200,
            category='Shopping',
            date=date.today()
        )

        response = self.client.get(reverse('expense_list'))

        self.assertContains(response, 'Test Expense')
        self.assertNotContains(response, 'Private Expense')
