from api.models import product
from rest_framework import serializers

class serializedproduct(serializers.ModelSerializer):
    class Meta:
        model=product
        fields=["id", "prod_name","description","price"]

    