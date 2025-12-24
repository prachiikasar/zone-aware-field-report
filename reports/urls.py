from django.urls import path

from .views import (
    ReportCreateView, 
    MyReportsListView, 
    ZoneReportsListView, 
    ReportStatusUpdateView
)

urlpatterns = [
    path('reports/', ReportCreateView.as_view(), name='report-create'),
    path('reports/my/', MyReportsListView.as_view(), name='my-reports'),
    path('reports/zone/', ZoneReportsListView.as_view(), name='zone-reports'),
    path('reports/<int:pk>/status/', ReportStatusUpdateView.as_view(), name='report-status'),
]