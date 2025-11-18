from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Bolim(models.Model):
    nomi = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nomi
    
    class Meta:
        verbose_name_plural = "Bo'limlar"

class Teg(models.Model):
    nomi = models.CharField(max_length=50)
    
    def __str__(self):
        return self.nomi
    
    class Meta:
        verbose_name_plural = "Teglar"

class Post(models.Model):
    sarlavhasi = models.CharField(max_length=200)
    matni = models.TextField()
    rasm = models.ImageField(upload_to='postlar/', blank=True, null=True)
    bolimi = models.ForeignKey(Bolim, on_delete=models.CASCADE)
    teglari = models.ManyToManyField(Teg, blank=True)
    muallif = models.ForeignKey(User, on_delete=models.CASCADE)
    tasdiqlangan = models.BooleanField(default=False)
    korilgan_soni = models.IntegerField(default=0)
    yaratilgan_vaqti = models.DateTimeField(auto_now_add=True)
    yangilangan_vaqti = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.sarlavhasi
    
    class Meta:
        verbose_name_plural = "Postlar"
        ordering = ['-yaratilgan_vaqti']

class Izoh(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='izohlar')
    foydalanuvchi = models.ForeignKey(User, on_delete=models.CASCADE)
    matni = models.TextField()
    yaratilgan_vaqti = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.foydalanuvchi.username} - {self.post.sarlavhasi}"
    
    class Meta:
        verbose_name_plural = "Izohlar"
        ordering = ['yaratilgan_vaqti']
