from django.db.models import F
from django.utils import timezone
from rest_framework.exceptions import ValidationError
from rest_framework.fields import SerializerMethodField, DateField, IntegerField
from rest_framework.serializers import ModelSerializer

from apps.models import CartItem, Cart, Product, User


class ProductListModelSerializer(ModelSerializer):
    favorites_count = IntegerField(read_only=True)

    class Meta:
        model = Product
        fields = '__all__'

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['favorites_count'] = instance.favorites.count()


class CardItemModelSerializer(ModelSerializer):
    total_price = SerializerMethodField(source='get_total_price', read_only=True)

    class Meta:
        model = CartItem
        fields = 'product', 'quantity', 'id', 'total_price'
        extra_kwargs = {
            'product': {'read_only': True},
            'quantity': {'write_only': True},
        }

    def create(self, validated_data):
        obj, created = Cart.objects.get_or_create(defaults={'quantity': F('quantity') + 1},
                                                  creat_defaults={'quantity': 1}, **validated_data)
        return obj

    def get_total_price(self, obj: CartItem) -> str:
        return str(obj.quantity * obj.product.price)


class UserRegisterModelSerializer(ModelSerializer):
    birth_date = DateField(write_only=True, format='%Y-%m-%d', required=True)

    class Meta:
        model = User
        fields = 'phone', 'birth_date'

    def validate(self, data):
        birth_date = data.get('birth_date')
        now_year = timezone.now().date()
        age = now_year.year - birth_date.year
        if age < 18:
            raise ValidationError("Yoshingiz 18dan baland bo'lishi kerak")
        return data
