from django.contrib import admin
from .models import Bolim, Teg, Post, Izoh

@admin.register(Bolim)
class BolimAdmin(admin.ModelAdmin):
    list_display = ['nomi']
    search_fields = ['nomi']

@admin.register(Teg)
class TegAdmin(admin.ModelAdmin):
    list_display = ['nomi']
    search_fields = ['nomi']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['sarlavhasi', 'muallif', 'bolimi', 'tasdiqlangan', 'korilgan_soni', 'yaratilgan_vaqti']
    list_filter = ['tasdiqlangan', 'bolimi', 'yaratilgan_vaqti']
    search_fields = ['sarlavhasi', 'matni', 'muallif__username']
    filter_horizontal = ['teglari']
    list_editable = ['tasdiqlangan']
    readonly_fields = ['korilgan_soni', 'yaratilgan_vaqti', 'yangilangan_vaqti']
    
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('sarlavhasi', 'matni', 'muallif')
        }),
        ('Kategoriyalar', {
            'fields': ('bolimi', 'teglari')
        }),
        ('Rasm', {
            'fields': ('rasm',)
        }),
        ('Holat', {
            'fields': ('tasdiqlangan', 'korilgan_soni')
        }),
        ('Vaqt', {
            'fields': ('yaratilgan_vaqti', 'yangilangan_vaqti')
        }),
    )

@admin.register(Izoh)
class IzohAdmin(admin.ModelAdmin):
    list_display = ['foydalanuvchi', 'post', 'yaratilgan_vaqti']
    list_filter = ['yaratilgan_vaqti']
    search_fields = ['matni', 'foydalanuvchi__username', 'post__sarlavhasi']
    readonly_fields = ['yaratilgan_vaqti']
