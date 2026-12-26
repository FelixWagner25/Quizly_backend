from rest_framework.permissions import BasePermission


class IsQuizOwner(BasePermission):
    """Grants access of user is quiz owner."""

    def has_object_permission(self, request, view, obj):
        """True if user is object's owner, otherwise false."""
        return obj.owner == request.user
