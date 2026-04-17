from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from orders.models import Order

class Command(BaseCommand):
    help = 'Создает группы пользователей и назначает права'

    def handle(self, *args, **options):
        # Создаем группу Managers
        managers_group, created = Group.objects.get_or_create(name='Managers')
        
        # Создаем группу Clients
        clients_group, created = Group.objects.get_or_create(name='Clients')
        
        # Права для менеджеров
        order_content_type = ContentType.objects.get_for_model(Order)
        
        # Добавляем права на управление заказами
        permissions = [
            'view_order',
            'change_order',
            'delete_order',
        ]
        
        for perm_name in permissions:
            try:
                permission = Permission.objects.get(
                    codename=perm_name,
                    content_type=order_content_type
                )
                managers_group.permissions.add(permission)
            except Permission.DoesNotExist:
                pass
        
        self.stdout.write(self.style.SUCCESS('Группы пользователей успешно созданы'))