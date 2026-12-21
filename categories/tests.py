from django.test import TestCase
from django.urls import reverse

from .models import Category


class CategoryTests(TestCase):
    def test_empty_list(self):
        response = self.client.get(reverse("category_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Категорий пока нет.")

    def test_create_and_detail(self):
        response = self.client.post(
            reverse("category_create"), {"name": "Новости", "description": "Описание"}
        )
        category = Category.objects.get(name="Новости")
        self.assertRedirects(response, reverse("category_detail", args=[category.pk]))
        self.assertContains(self.client.get(reverse("category_detail", args=[category.pk])), "Описание")

    def test_invalid_and_duplicate_names(self):
        url = reverse("category_create")
        self.assertEqual(self.client.post(url, {"name": ""}).status_code, 200)
        Category.objects.create(name="Новости")
        response = self.client.post(url, {"name": "Новости"})
        self.assertTrue(response.context["form"].errors)
        self.assertEqual(Category.objects.count(), 1)

    def test_edit(self):
        category = Category.objects.create(name="Старая")
        response = self.client.post(
            reverse("category_edit", args=[category.pk]), {"name": "Новая", "description": ""}
        )
        self.assertRedirects(response, reverse("category_detail", args=[category.pk]))
        category.refresh_from_db()
        self.assertEqual(category.name, "Новая")

    def test_delete(self):
        category = Category.objects.create(name="Новости")
        url = reverse("category_delete", args=[category.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertTrue(Category.objects.filter(pk=category.pk).exists())
        self.assertRedirects(self.client.post(url), reverse("category_list"))
        self.assertFalse(Category.objects.filter(pk=category.pk).exists())

    def test_missing_category(self):
        for name in ("category_detail", "category_edit", "category_delete"):
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name, args=[9999])).status_code, 404)
