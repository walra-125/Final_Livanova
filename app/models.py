from django.db import models
from django.contrib.auth.models import User

# Расширение пользователя
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    gender = models.CharField(max_length=10)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    interests = models.TextField()
    status = models.CharField(max_length=50, default='Online')
    privacy_private = models.BooleanField(default=False)
    likes_count = models.PositiveIntegerField(default='0')
    main_photo = models.ForeignKey('Photo', null=True, blank=True, on_delete=models.SET_NULL, related_name='main_of')

# Фото галерея
class Photo(models.Model):
    profile = models.ForeignKey(UserProfile, related_name='photos', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='photos/')
    is_main = models.BooleanField(default=False)

# Лайки / Дизлайки
class LikeDislike(models.Model):
    from_user = models.ForeignKey(User, related_name='likes_given', on_delete=models.CASCADE)
    to_user = models.ForeignKey(User, related_name='likes_received', on_delete=models.CASCADE)
    is_like = models.BooleanField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('from_user', 'to_user')

# История просмотров
class ProfileViewHistory(models.Model):
    viewer = models.ForeignKey(User, related_name='viewed_profiles', on_delete=models.CASCADE)
    viewed = models.ForeignKey(User, related_name='viewed_by_users', on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)

# Сообщения
class Message(models.Model):
    sender = models.ForeignKey(User, related_name='sent_messages', on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name='received_messages', on_delete=models.CASCADE)
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

# Приглашения
class Invitation(models.Model):
    from_user = models.ForeignKey(User, related_name='sent_invitations', on_delete=models.CASCADE)
    to_user = models.ForeignKey(User, related_name='received_invitations', on_delete=models.CASCADE)
    message = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20, default='pending') # pending, accepted, declined
    timestamp = models.DateTimeField(auto_now_add=True)

# Обмен контактами
class Contact(models.Model):
    user1 = models.ForeignKey(User, related_name='contacts_initiated', on_delete=models.CASCADE)
    user2 = models.ForeignKey(User, related_name='contacts_received', on_delete=models.CASCADE)
    contact_info = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
