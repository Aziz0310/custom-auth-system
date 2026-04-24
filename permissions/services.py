from .models import UserRole, AccessRule

def check_permission(user, element_name, action, obj_owner_id=None):
    roles = UserRole.objects.filter(user=user)

    for ur in roles:
        rules = AccessRule.objects.filter(role=ur.role, element__name=element_name)

        for rule in rules:
            if action == "read":
                if rule.read_all_permission:
                    return True

                if rule.read_permission and obj_owner_id == user.id:
                    return True

    return False