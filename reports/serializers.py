from rest_framework import serializers
from .models import FieldReport, Zone
from django.utils import timezone

class FieldReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = FieldReport
        fields = '__all__'
        read_only_fields = (
            'zone', 'submitted_by', 'submitted_at', 'is_risky', 'status'
        )

    def create(self, validated_data):
        lat = validated_data.get('latitude')
        lng = validated_data.get('longitude')

        # Auto-assign Zone based on coordinates
        assigned_zone = Zone.objects.filter(
            min_latitude__lte=lat, max_latitude__gte=lat,
            min_longitude__lte=lng, max_longitude__gte=lng
        ).first()

        #Reject if outside all zones
        if not assigned_zone:
            raise serializers.ValidationError({"location": "Submission is outside any configured zone."})

       
        current_hour = timezone.localtime().hour
        is_risky = current_hour >= 18

        # Attach the logic-calculated fields
        validated_data['zone'] = assigned_zone
        validated_data['submitted_by'] = self.context['request'].user
        validated_data['is_risky'] = is_risky
        
        return super().create(validated_data)

class StatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = FieldReport
        fields = ['status'] 

    def validate_status(self, value):
        if value not in ['APPROVED', 'REJECTED']:
            raise serializers.ValidationError("Status must be 'APPROVED' or 'REJECTED'.")
        return value