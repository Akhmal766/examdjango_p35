from django.db.models.aggregates import Count
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.generics import ListAPIView, CreateAPIView
from rest_framework.permissions import IsAuthenticated

from apps.models import Product, User, CartItem
from apps.serializers import CardItemModelSerializer, ProductListModelSerializer, UserRegisterModelSerializer


@extend_schema(tags=['product'])
class ProductListAPicView(ListAPIView):
    queryset = Product.objects.annotate(favorites_count=Count('favored_by')).all()
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ('name',)
    ordering_fields = ('price',)
    serializer_class = ProductListModelSerializer


@extend_schema(tags=['user'])
class CartItemListAPIView(ListAPIView):
    queryset = CartItem.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = None
    serializer_class = CardItemModelSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        return qs.filter(cart__user=self.request.user)


@extend_schema(tags=['auth'])
class UserRegisterAPIView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterModelSerializer
    pagination_class = None
