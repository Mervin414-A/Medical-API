from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import MedicineOrder
from .serializers import MedicineOrderSerializer


class MedicineOrderListCreateView(
    generics.ListCreateAPIView
):

    serializer_class = MedicineOrderSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MedicineOrder.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user
        )


class MedicineOrderDetailView(
    generics.RetrieveAPIView
):

    serializer_class = MedicineOrderSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MedicineOrder.objects.filter(
            user=self.request.user
        )