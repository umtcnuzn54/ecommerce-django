from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import (
    Product, ProductImage, ProductVariant,
    ContactMessage, Favorite, UserProfile, Address,
    Order, OrderItem, Comment
)

class ProductResource(resources.ModelResource):
    class Meta:
        model = Product
        import_id_fields = ['name']
        fields = (
            'name', 'category', 'sub_category', 'brand', 'price', 'old_price',
            'is_popular', 'campaign', 'rating', 'reviews',
            'free_shipping', 'gender', 'color', 'tag', 'specs', 'description'
        )

class ProductVariantResource(resources.ModelResource):
    class Meta:
        model = ProductVariant
        import_id_fields = ['product', 'size']
        fields = ('product__name', 'size', 'stock')

class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1
    min_num = 1
    max_num = 10

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

@admin.register(Product)
class ProductAdmin(ImportExportModelAdmin):
    resource_class = ProductResource
    list_display = ['name', 'price', 'category', 'is_popular']
    inlines = [ProductVariantInline, ProductImageInline]

@admin.register(ProductVariant)
class ProductVariantAdmin(ImportExportModelAdmin):
    resource_class = ProductVariantResource
    list_display = ('product', 'size', 'stock')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at', 'product')
    search_fields = ('user__email', 'product__name', 'text')
    ordering = ('-created_at',)

admin.site.register(Favorite)
admin.site.register(ContactMessage)
admin.site.register(UserProfile)
admin.site.register(Address)
admin.site.register(Order)
admin.site.register(OrderItem)
