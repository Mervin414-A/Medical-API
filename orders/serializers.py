from rest_framework import serializers
from .models import MedicineOrder


class MedicineOrderSerializer(serializers.ModelSerializer):

    class Meta:
        model = MedicineOrder

        fields = [
            'id',
            'medicine_name',
            'quantity',
            'dosage',
            'delivery_address',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
        ]

    def validate_medicine_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Medicine name cannot be empty."
            )

        return value

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be greater than zero."
            )

        return value

    def validate_dosage(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Dosage cannot be empty."
            )

        return value

    def validate_delivery_address(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Delivery address cannot be empty."
            )

        return value