from django.db import models
from django.utils import timezone

CATEGORY_CHOICES = [
    ("Giyim & Moda", "Giyim & Moda"),
    ("Elektronik", "Elektronik"),
    ("Ev & Yaşam", "Ev & Yaşam"),
    ("Kozmetik & Kişisel Bakım", "Kozmetik & Kişisel Bakım"),
    ("Ayakkabı", "Ayakkabı"),
    ("Spor & Outdoor", "Spor & Outdoor"),
    ("Aksesuar", "Aksesuar"),
]

SUBCATEGORY_CHOICES = [
    ("Tişört", "Tişört"),
    ("Pantolon", "Pantolon"),
    ("Elbise", "Elbise"),
    ("Ceket", "Ceket"),
    ("Etek", "Etek"),
    ("Gömlek", "Gömlek"),
    ("Sweatshirt", "Sweatshirt"),
    ("Mont", "Mont"),
    ("Takım Elbise", "Takım Elbise"),

    ("Telefon", "Telefon"),
    ("Bilgisayar", "Bilgisayar"),
    ("Mouse", "Mouse"),
    ("Kulaklık", "Kulaklık"),
    ("Tablet", "Tablet"),
    ("Akıllı Saat", "Akıllı Saat"),
    ("Televizyon", "Televizyon"),
    ("Oyun Konsolu", "Oyun Konsolu"),

    ("Yatak Örtüsü", "Yatak Örtüsü"),
    ("Perde", "Perde"),
    ("Dekoratif Ürün", "Dekoratif Ürün"),
    ("Aydınlatma", "Aydınlatma"),
    ("Mutfak Gereçleri", "Mutfak Gereçleri"),
    ("Mobilya", "Mobilya"),
    ("Halı", "Halı"),

    ("Ruj", "Ruj"),
    ("Fondöten", "Fondöten"),
    ("Maskara", "Maskara"),
    ("Parfüm", "Parfüm"),
    ("Yüz Temizleyici", "Yüz Temizleyici"),
    ("Nemlendirici", "Nemlendirici"),
    ("Saç Şampuanı", "Saç Şampuanı"),
    ("Tıraş Makinesi", "Tıraş Makinesi"),

    ("Sneaker", "Sneaker"),
    ("Bot", "Bot"),
    ("Topuklu Ayakkabı", "Topuklu Ayakkabı"),
    ("Sandalet", "Sandalet"),
    ("Koşu Ayakkabısı", "Koşu Ayakkabısı"),
    ("Klasik Ayakkabı", "Klasik Ayakkabı"),
    ("Ev Terliği", "Ev Terliği"),

    ("Koşu Ekipmanları", "Koşu Ekipmanları"),
    ("Yoga Matı", "Yoga Matı"),
    ("Kamp Malzemeleri", "Kamp Malzemeleri"),
    ("Fitness Eldiveni", "Fitness Eldiveni"),
    ("Bisiklet", "Bisiklet"),
    ("Spor Çantası", "Spor Çantası"),
    ("Dalış Ekipmanları", "Dalış Ekipmanları"),

    ("Saat", "Saat"),
    ("Gözlük", "Gözlük"),
    ("Çanta", "Çanta"),
    ("Kolye", "Kolye"),
    ("Küpe", "Küpe"),
    ("Şapka", "Şapka"),
    ("Kemer", "Kemer"),
    ("Bileklik", "Bileklik"),
]


class Product(models.Model):
    GENDER_CHOICES = [
        ("Unisex", "Unisex"),
        ("Kadın", "Kadın"),
        ("Erkek", "Erkek"),
    ]

    SIZE_CHOICES = [
        ("XS", "XS"),
        ("S", "S"),
        ("M", "M"),
        ("L", "L"),
        ("XL", "XL"),
    ]

    COLOR_CHOICES = [
    ("Siyah", "Siyah"),
    ("Beyaz", "Beyaz"),
    ("Gri", "Gri"),
    ("Lacivert", "Lacivert"),
    ("Mavi", "Mavi"),
    ("Açık Mavi", "Açık Mavi"),
    ("Koyu Mavi", "Koyu Mavi"),
    ("Kırmızı", "Kırmızı"),
    ("Bordo", "Bordo"),
    ("Pembe", "Pembe"),
    ("Açık Pembe", "Açık Pembe"),
    ("Mor", "Mor"),
    ("Lila", "Lila"),
    ("Yeşil", "Yeşil"),
    ("Açık Yeşil", "Açık Yeşil"),
    ("Haki", "Haki"),
    ("Turkuaz", "Turkuaz"),
    ("Turuncu", "Turuncu"),
    ("Sarı", "Sarı"),
    ("Bej", "Bej"),
    ("Krem", "Krem"),
    ("Kahverengi", "Kahverengi"),
    ("Vizon", "Vizon"),
    ("Altın", "Altın"),
    ("Gümüş", "Gümüş"),
    ("Bakır", "Bakır"),
    ("Şeffaf", "Şeffaf"),
    ("Desenli", "Desenli"),
    ("Çok Renkli", "Çok Renkli")
]


    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    old_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    image = models.ImageField(upload_to="products/")
    is_popular = models.BooleanField(default=False)
    campaign = models.CharField(max_length=100, blank=True)

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    sub_category = models.CharField(max_length=50, choices=SUBCATEGORY_CHOICES, blank=True)
    brand = models.CharField(max_length=50)
    rating = models.FloatField(default=0)
    reviews = models.IntegerField(default=0)
    free_shipping = models.BooleanField(default=False)

    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    color = models.CharField(max_length=20, choices=COLOR_CHOICES, blank=True)
    tag = models.CharField(max_length=50, blank=True)
    specs = models.TextField(blank=True)

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"

class ProductVariant(models.Model):
    SIZE_CHOICES = [
        ("STD", "STD"),  
        ("XS", "XS"),
        ("S", "S"),
        ("M", "M"),
        ("L", "L"),
        ("XL", "XL"),
        ("36", "36"),
        ("37", "37"),
        ("38", "38"),
        ("39", "39"),
        ("40", "40"),
        ("41", "41"),
        ("42", "42"),
        ("43", "43"),
        ("44", "44"),
        ("45", "45"),
    ]

    product = models.ForeignKey(Product, related_name="variants", on_delete=models.CASCADE)
    size = models.CharField(max_length=10, choices=SIZE_CHOICES)
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.product.name} - {self.size} ({self.stock} adet)"

from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Profil - {self.user.username}"

class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/gallery/')

    def __str__(self):
        return f"{self.product.name} Resmi"

class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="addresses")
    label = models.CharField(max_length=50) 
    full_address = models.TextField()
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.label} - {self.user.email}"



class Comment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.product.name}"

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order_id = models.CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True)
    address = models.TextField()
    total = models.FloatField()
    installment = models.IntegerField(default=1)
    bank_name = models.CharField(max_length=100, blank=True)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    STATUS_CHOICES = [
        ('Hazırlanıyor', 'Hazırlanıyor'),
        ('Kargoya Verildi', 'Kargoya Verildi'),
        ('Teslim Edildi', 'Teslim Edildi'),  
    ]
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='Hazırlanıyor')
    tracking_number = models.CharField(max_length=50, blank=True, null=True)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product_name = models.CharField(max_length=255)
    quantity = models.IntegerField()
    price = models.FloatField()
    image = models.URLField(blank=True) 

from .models import Product  

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')  
