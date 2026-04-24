from django.core.management.base import BaseCommand
from users.models import User
from permissions.models import Role, BusinessElement, UserRole, AccessRule


class Command(BaseCommand):
    help = 'Seed roles and permissions'

    def handle(self, *args, **kwargs):
        # 1. роли
        admin_role, _ = Role.objects.get_or_create(name="admin")

        # 2. бизнес объект
        orders, _ = BusinessElement.objects.get_or_create(name="orders")

        # 3. правила
        AccessRule.objects.get_or_create(
            role=admin_role,
            element=orders,
            defaults={
                "read_permission": True,
                "read_all_permission": True,
                "create_permission": True,
                "update_permission": True,
                "update_all_permission": True,
                "delete_permission": True,
                "delete_all_permission": True,
            }
        )

        # 4. пользователь
        user = User.objects.first()

        if not user:
            self.stdout.write(self.style.ERROR("No users found"))
            return

        # 5. назначаем роль
        UserRole.objects.get_or_create(user=user, role=admin_role)

        self.stdout.write(self.style.SUCCESS("Roles seeded successfully"))