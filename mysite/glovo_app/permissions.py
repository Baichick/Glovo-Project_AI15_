from rest_framework import permissions


class ReviewOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user == obj.user


class StoreOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user == obj.owner:
            return True
        return False


class ProductOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user == obj.store.owner:
            return True
        return False


class ReviewClient(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.role == 'client'