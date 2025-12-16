from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import CommentListCreateView
from .views import (
    ProductViewSet,RegisterView,send_verification_code,
    verify_code_and_register,
    login_view,
    send_reset_code,
    reset_password,
    ContactMessageView,
    discounted_products,
    category_structure,
    update_profile,
    change_password,
    get_profile,
    user_addresses,
    delete_address,
    OrderCreateView,
    UserOrderListView,
    FavoriteListView,
    FavoriteToggleView,OrderDetailView,ProductSearchView,
)

router = DefaultRouter()
router.register('products', ProductViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/send-code/', send_verification_code, name='send-code'),
    path('api/verify-and-register/', verify_code_and_register, name='verify-and-register'),
    path('api/login/', login_view, name='login'),
    path('api/send-reset-code/', send_reset_code, name='send-reset-code'),
    path('api/reset-password/', reset_password, name='reset-password'),
    path('api/contact/', ContactMessageView.as_view(), name='contact'),
    path('api/discounted-products/', views.discounted_products),
    path('api/kategoriler/', views.category_structure),
    path('api/update-profile/', update_profile),
    path('api/change-password/', change_password),
    path('api/get-profile/', get_profile, name='get-profile'),
    path('api/addresses/', user_addresses),
    path('api/addresses/delete/', delete_address),
    path('api/reduce-stock/', views.reduce_stock, name='reduce_stock'),
    path('api/orders/', OrderCreateView.as_view(), name='create-order'),
    path('api/my-orders/', UserOrderListView.as_view(), name='my-orders'),
    path('api/favorites/', FavoriteListView.as_view()),
    path('api/favorites/toggle/', FavoriteToggleView.as_view()),
    path('api/order-detail/', OrderDetailView.as_view(), name='order-detail'),
    path('api/search-products/', ProductSearchView.as_view()),
      path('api/comments/', CommentListCreateView.as_view(), name='comments'),
]

from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
