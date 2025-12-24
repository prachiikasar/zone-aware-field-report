from rest_framework import generics, status
from rest_framework.response import Response
from .models import FieldReport
from .serializers import FieldReportSerializer, StatusUpdateSerializer
from .permissions import IsSupervisorOfZone

# 1. POST /api/reports/
class ReportCreateView(generics.CreateAPIView):
    queryset = FieldReport.objects.all()
    serializer_class = FieldReportSerializer

# 2. GET /api/reports/my/
class MyReportsListView(generics.ListAPIView):
    serializer_class = FieldReportSerializer
    def get_queryset(self):
        return FieldReport.objects.filter(submitted_by=self.request.user)

# 3. GET /api/reports/zone/
class ZoneReportsListView(generics.ListAPIView):
    serializer_class = FieldReportSerializer
    permission_classes = [IsSupervisorOfZone]

    def get_queryset(self):
        return FieldReport.objects.filter(zone=self.request.user.profile.zone)

# 4. PATCH /api/reports/{id}/status/
class ReportStatusUpdateView(generics.UpdateAPIView):
    queryset = FieldReport.objects.all()
    serializer_class = StatusUpdateSerializer
    permission_classes = [IsSupervisorOfZone]

    def patch(self, request, *args, **kwargs):
        report = self.get_object()
        # RULE: Supervisor cannot approve their own report
        if report.submitted_by == request.user:
            return Response({"error": "You cannot approve your own report."}, status=status.HTTP_403_FORBIDDEN)
        
        return super().patch(request, *args, **kwargs)