from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Product, Order, OrderItem

class StoreTests(TestCase):
    def setUp(self):
        # Create Category
        self.category = Category.objects.create(
            name='Test Tech',
            slug='test-tech',
            description='Test category description'
        )
        
        # Create Product
        self.product = Product.objects.create(
            category=self.category,
            name='Test Headphones',
            slug='test-headphones',
            description='Test headphones description',
            price=99.99,
            stock=10,
            available=True
        )

    def test_product_list_view(self):
        """Test catalog home page renders products."""
        response = self.client.get(reverse('store:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Headphones')
        self.assertTemplateUsed(response, 'store/product/list.html')

    def test_product_list_by_category_view(self):
        """Test filtering by category slug."""
        response = self.client.get(reverse('store:product_list_by_category', args=[self.category.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Headphones')

    def test_product_detail_view(self):
        """Test product detail page."""
        response = self.client.get(reverse('store:product_detail', args=[self.product.id, self.product.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test headphones description')

    def test_product_search(self):
        """Test searching products by query parameter."""
        response = self.client.get(reverse('store:product_list'), {'q': 'Headphones'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Headphones')

        # Test search with no matches
        response_empty = self.client.get(reverse('store:product_list'), {'q': 'NonExistentProduct'})
        self.assertNotContains(response_empty, 'Test Headphones')

    def test_cart_add_and_detail(self):
        """Test adding item to session cart and viewing it."""
        response = self.client.post(
            reverse('store:cart_add', args=[self.product.id]),
            {'quantity': 2, 'override': 'False'}
        )
        # Should redirect to cart detail
        self.assertRedirects(response, reverse('store:cart_detail'))
        
        # Check cart detail page contains product details
        detail_response = self.client.get(reverse('store:cart_detail'))
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Test Headphones')
        self.assertContains(detail_response, '$199.98') # 2 * 99.99

    def test_checkout_and_order_creation(self):
        """Test checkout flow, order placement, and stock decrement."""
        # 1. Add item to cart
        self.client.post(
            reverse('store:cart_add', args=[self.product.id]),
            {'quantity': 3, 'override': 'False'}
        )
        
        # 2. Checkout
        checkout_response = self.client.post(
            reverse('store:checkout'),
            {
                'first_name': 'John',
                'last_name': 'Doe',
                'email': 'john@example.com',
                'address': '123 Main St',
                'postal_code': '12345',
                'city': 'TestCity'
            }
        )
        # Should redirect to order success page
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.first()
        self.assertRedirects(checkout_response, reverse('store:order_success', args=[order.id]))
        
        # Verify order items
        self.assertEqual(OrderItem.objects.count(), 1)
        item = OrderItem.objects.first()
        self.assertEqual(item.product, self.product)
        self.assertEqual(item.quantity, 3)
        
        # Verify stock decremented
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 7) # 10 - 3
