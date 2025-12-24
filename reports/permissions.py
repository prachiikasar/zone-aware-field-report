from rest_framework import permissions

class IsSupervisorOfZone(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
      
        return (request.user.profile.role == 'SUP' and 
                request.user.profile.zone == obj.zone)