from rest_framework.viewsets import ModelViewSet
from .models import Product
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import ProductSerializer
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
import random
import json
from rest_framework.views import APIView
from datetime import timedelta


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer



verification_codes = {}

class RegisterView(APIView):
    def post(self, request):
        print("Angular'dan gelen POST:", request.data)
        ...

@csrf_exempt
def send_verification_code(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')

            if not email:
                return JsonResponse({'success': False, 'message': 'E-posta gerekli.'}, status=400)

            code = str(random.randint(1000, 9999))
            verification_codes[email] = code

            send_mail(
                subject='E-Ticaret Doğrulama Kodunuz',
                message=f'Merhaba,\n\nKayıt işlemini tamamlamak için doğrulama kodunuz: {code}\n\nİyi alışverişler!',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )

            return JsonResponse({'success': True, 'message': 'Kod gönderildi.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'error': 'Sadece POST isteği kabul edilir.'}, status=405)

@csrf_exempt
def login_with_token(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            password = data.get('password')
            remember_me = data.get('remember_me', False)

            user = authenticate(username=email, password=password)

            if user:
                refresh = RefreshToken.for_user(user)

                if remember_me:
                    refresh.set_exp(lifetime=timedelta(days=7))
                else:
                    refresh.set_exp(lifetime=timedelta(hours=1))

                return JsonResponse({
                    'success': True,
                    'access': str(refresh.access_token),
                    'refresh': str(refresh),
                    'message': 'Giriş başarılı.'
                })
            else:
                return JsonResponse({'success': False, 'message': 'Hatalı bilgiler'}, status=401)

        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'error': 'POST gerekli.'}, status=405)
@csrf_exempt
def verify_code_and_register(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            password = data.get('password')
            code = data.get('code')

            if not (email and password and code):
                return JsonResponse({'success': False, 'message': 'Tüm alanlar zorunludur.'}, status=400)

            saved_code = verification_codes.get(email)

            if not saved_code or saved_code != code:
                return JsonResponse({'success': False, 'message': 'Kod hatalı veya süresi doldu.'}, status=400)

            if User.objects.filter(username=email).exists():
                return JsonResponse({'success': False, 'message': 'Bu e-posta zaten kayıtlı.'}, status=400)

            User.objects.create_user(username=email, email=email, password=password)
            del verification_codes[email]  

            return JsonResponse({'success': True, 'message': 'Kayıt başarılı.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'error': 'Sadece POST isteği kabul edilir.'}, status=405)

from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            password = data.get('password')

            user = authenticate(username=email, password=password)

            if user is not None:
                return JsonResponse({'success': True, 'message': 'Giriş başarılı.'})
            else:
                return JsonResponse({'success': False, 'message': 'Geçersiz giriş bilgileri.'}, status=401)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'error': 'Sadece POST kabul edilir.'}, status=405)

@csrf_exempt
def send_reset_code(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')

            if not email:
                return JsonResponse({'success': False, 'message': 'E-posta gerekli.'}, status=400)

            if not User.objects.filter(email=email).exists():
                return JsonResponse({'success': True, 'message': 'Varsa gönderildi.'})  

            code = str(random.randint(1000, 9999))
            verification_codes[email] = code  

            send_mail(
                subject='Şifre Sıfırlama Kodunuz',
                message=f'Sıfırlama kodunuz: {code}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )

            return JsonResponse({'success': True, 'message': 'Kod gönderildi.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'error': 'POST isteği gerekli.'}, status=405)

@csrf_exempt
def reset_password(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            code = data.get('code')
            new_password = data.get('new_password')

            if not (email and code and new_password):
                return JsonResponse({'success': False, 'message': 'Tüm alanlar zorunlu.'}, status=400)

            saved_code = verification_codes.get(email)
            if not saved_code or saved_code != code:
                return JsonResponse({'success': False, 'message': 'Kod hatalı veya süresi doldu.'}, status=400)

            user = User.objects.get(email=email)
            user.set_password(new_password)
            user.save()

            del verification_codes[email]
            return JsonResponse({'success': True, 'message': 'Şifre sıfırlandı.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'error': 'POST isteği gerekli.'}, status=405)


from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from django.conf import settings
from .models import ContactMessage
from .serializers import ContactMessageSerializer

class ContactMessageView(APIView):
    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

            subject = request.data.get('subject', 'İletişim Formu')
            message = f"Yeni mesaj geldi:\n\nAd: {request.data['name']}\nE-posta: {request.data['email']}\nKonu: {subject}\nMesaj:\n{request.data['message']}"
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
                fail_silently=False,
            )
            return Response({'success': True, 'message': 'Mesaj alındı.'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.decorators import api_view
from rest_framework.response import Response
import random

@api_view(['GET'])
def discounted_products(request):
    discounted = Product.objects.filter(old_price__isnull=False)
    random_4 = random.sample(list(discounted), min(4, len(discounted)))
    serializer = ProductSerializer(random_4, many=True)
    return Response(serializer.data)



from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product

@api_view(['GET'])
def category_structure(request):
    data = {}
    products = Product.objects.all()

    for p in products:
        category = p.category
        sub_category = p.sub_category or "Genel"
        tag = p.tag or "Ürünler"

        if category not in data:
            data[category] = {}

        if sub_category not in data[category]:
            data[category][sub_category] = []

        if p.name not in data[category][sub_category]:
            data[category][sub_category].append(p.name)

    return Response(data)

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import UserUpdateSerializer

User = get_user_model()

@api_view(['POST', 'PUT'])
def update_profile(request):
    email = request.data.get('email')
    user = User.objects.filter(email=email).first()
    if not user:
        return Response({'error': 'Kullanıcı bulunamadı'}, status=404)

    serializer = UserUpdateSerializer(user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({"success": True})
    return Response(serializer.errors, status=400)



from rest_framework import status

@api_view(['POST'])
def change_password(request):
    email = request.data.get('email')
    old_password = request.data.get('old_password')
    new_password = request.data.get('new_password')

    from django.contrib.auth.models import User
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({"error": "Kullanıcı bulunamadı."}, status=404)

    if not user.check_password(old_password):
        return Response({"error": "Mevcut şifre hatalı."}, status=400)

    if len(new_password) < 6 or not any(char.isdigit() for char in new_password):
        return Response({"error": "Şifre en az 6 karakter ve bir rakam içermelidir."}, status=400)

    user.set_password(new_password)
    user.save()

    return Response({"success": "Şifre başarıyla güncellendi."})

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

@api_view(['GET'])
def get_profile(request):
    email = request.GET.get('email')
    user = User.objects.filter(email=email).first()
    if not user:
        return Response({"error": "Kullanıcı bulunamadı"}, status=404)
    
    return Response({
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "phone": user.profile.phone if hasattr(user, "profile") else ""
    })


from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Address
from .serializers import AddressSerializer

@api_view(['POST'])
def user_addresses(request):
    email = request.data.get('email')
    user = User.objects.filter(email=email).first()
    
    if not user:
        return Response({'success': False, 'message': 'Kullanıcı bulunamadı'}, status=404)

    Address.objects.filter(user=user, is_default=True).update(is_default=False)

    serializer = AddressSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=user)
        return Response({'success': True})
    return Response({'success': False, 'errors': serializer.errors})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def delete_address(request):
    user = request.user
    label = request.data.get('label')
    full = request.data.get('full')

    if not label or not full:
        return Response({'success': False, 'message': 'Eksik veri.'}, status=400)

    deleted, _ = Address.objects.filter(user=user, label=label, full=full).delete()
    if deleted:
        return Response({'success': True})
    return Response({'success': False, 'message': 'Adres bulunamadı.'}, status=404)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product, ProductVariant

@api_view(['POST'])
def reduce_stock(request):
    try:
        items = request.data.get('items', [])
        for item in items:
            product_id = item.get('id')
            size = item.get('size')
            quantity = item.get('quantity')

            variant = ProductVariant.objects.filter(product_id=product_id, size=size).first()
            if variant:
                if variant.stock >= quantity:
                    variant.stock -= quantity
                    variant.save()
                else:
                    return Response({'success': False, 'message': f'{variant.size} beden için stok yetersiz.'}, status=400)

        return Response({'success': True})
    except Exception as e:
        return Response({'success': False, 'error': str(e)}, status=500)


from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import OrderSerializer
from django.core.mail import send_mail
from django.conf import settings

class OrderCreateView(APIView):
    def post(self, request):
        email = request.data.get('email')
        user = User.objects.filter(email=email).first()  

        if not user:
            return Response({'success': False, 'message': 'Kullanıcı bulunamadı.'}, status=404)

        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            order = serializer.save(user=user)  

            subject = f"Yeni Sipariş: {order.order_id}"
            message = f"""
Yeni bir sipariş alındı:

Sipariş No: {order.order_id}
Ad Soyad: {user.get_full_name() or user.username}
Adres: {order.address}
Tutar: {order.total} TL

Sipariş Detayları:
"""
            for item in order.items.all():
                message += f"- {item.product_name} x {item.quantity} = {item.price * item.quantity} TL\n"

            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, ['sirket@mail.com'])

            return Response({'success': True})
        print("❌ Sipariş formu hatalı:", serializer.errors)
        return Response(serializer.errors, status=400)

from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Order
from .serializers import OrderSerializer

class UserOrderListView(APIView):
    def get(self, request):
        email = request.GET.get('email')
        if not email:
            return Response({'error': 'Email parametresi eksik.'}, status=400)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'orders': []})  

        orders = Order.objects.filter(user=user).order_by('-date')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Favorite, Product
from .serializers import FavoriteSerializer
from django.contrib.auth.models import User

class FavoriteListView(APIView):
    def get(self, request):
        email = request.query_params.get('email')
        user = User.objects.filter(email=email).first()
        if not user:
            return Response([], status=200)
        
        favorites = Favorite.objects.filter(user=user).select_related('product')
        data = [
            {
                'id': f.product.id,
                'name': f.product.name,
                'price': f.product.price,
                'image': f.product.image.url if f.product.image else None
            }
            for f in favorites
        ]
        return Response(data)

class FavoriteToggleView(APIView):
    def post(self, request):
        email = request.data.get('email')
        product_id = request.data.get('product_id')
        user = User.objects.filter(email=email).first()
        product = Product.objects.filter(id=product_id).first()

        if not user or not product:
            return Response({'error': 'User or Product not found'}, status=400)

        fav, created = Favorite.objects.get_or_create(user=user, product=product)
        if not created:
            fav.delete()
            return Response({'status': 'removed'})
        return Response({'status': 'added'})

class OrderDetailView(APIView):
    def get(self, request):
        order_id = request.query_params.get('order_id')
        order = Order.objects.filter(order_id=order_id).first()

        if not order:
            return Response({'error': 'Order not found'}, status=404)

        data = {
            'orderId': order.order_id,
            'date': order.created_at.strftime('%Y-%m-%d %H:%M'),
            'status': order.status,
            'trackingNumber': order.tracking_number,
            'estimatedDelivery': (order.created_at + timedelta(days=7)).strftime('%d.%m.%Y'),
            'address': order.address,
            'orderNote': order.note,
            'total': order.total,
            'items': [
                {
                    'name': item.product_name,
                    'quantity': item.quantity,
                    'price': item.price,
                    'image': item.image or None
                }
                for item in order.items.all()
            ]
        }

        return Response(data)

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product

class ProductSearchView(APIView):
    def get(self, request):
        query = request.GET.get('query', '')
        if len(query) < 2:
            return Response([])
        results = Product.objects.filter(name__icontains=query)[:10]
        return Response([
            {'id': p.id, 'name': p.name} for p in results
        ])
from rest_framework import generics, permissions
from .models import Comment
from .serializers import CommentSerializer

class CommentListCreateView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        product_id = self.request.query_params.get('product')
        return Comment.objects.filter(product_id=product_id).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

