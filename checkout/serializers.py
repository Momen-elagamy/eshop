from rest_framework import serializers
from .models import Checkout

class CheckoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Checkout
        fields = '__all__'

    def validate(self, data):
        """Validate payment details based on the selected method."""
        payment_method = data.get("payment_method")

        if payment_method in ['visa', 'mastercard', 'mada']:
            if not all([data.get("card_number"), data.get("expiry_date"), data.get("cvv")]):
                raise serializers.ValidationError("Card details are required for this payment method.")

        if payment_method == 'paypal' and not data.get("paypal_email"):
            raise serializers.ValidationError("PayPal email is required for PayPal payments.")

        return data
