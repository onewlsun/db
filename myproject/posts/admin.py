from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from .models import Post

admin_group, _ = Group.objects.get_or_create(name='Администратор')
editor_group, _ = Group.objects.get_or_create(name='Редактор')
user_group, _ = Group.objects.get_or_create(name='Пользователь')

content_type = ContentType.objects.get_for_model(Post)
permissions = Permission.objects.filter(content_type=content_type)

admin_group.permissions.set(permissions)  
editor_group.permissions.set([
    permissions.get(codename='add_post'),
    permissions.get(codename='change_post'),
])

user_group.permissions.set([
    permissions.get(codename='view_post')
])