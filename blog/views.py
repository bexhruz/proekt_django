from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from .models import Post, Bolim, Teg, Izoh
from .forms import RoyxatdanOtishForma, PostQoshishForma, IzohQoshishForma

def asosiy_sahifa(request):
    tasdiqlangan_postlar = Post.objects.filter(tasdiqlangan=True)
    
    eng_yangi_postlar = tasdiqlangan_postlar.order_by('-yaratilgan_vaqti')[:5]
    eng_kop_korilgan_postlar = tasdiqlangan_postlar.order_by('-korilgan_soni')[:5]
    
    hafta_oldin = timezone.now() - timedelta(days=7)
    haftaning_postlari = tasdiqlangan_postlar.filter(
        yaratilgan_vaqti__gte=hafta_oldin
    ).order_by('-korilgan_soni')[:5]
    
    oy_oldin = timezone.now() - timedelta(days=30)
    oyning_postlari = tasdiqlangan_postlar.filter(
        yaratilgan_vaqti__gte=oy_oldin
    ).order_by('-korilgan_soni')[:5]
    
    tavsiya_qilingan_postlar = tasdiqlangan_postlar.order_by('-korilgan_soni')[:5]
    
    kontekst = {
        'eng_yangi_postlar': eng_yangi_postlar,
        'eng_kop_korilgan_postlar': eng_kop_korilgan_postlar,
        'haftaning_postlari': haftaning_postlari,
        'oyning_postlari': oyning_postlari,
        'tavsiya_qilingan_postlar': tavsiya_qilingan_postlar,
    }
    
    return render(request, 'blog/asosiy_sahifa.html', kontekst)

def post_sahifasi(request, post_id):
    post = get_object_or_404(Post, id=post_id, tasdiqlangan=True)
    
    post.korilgan_soni += 1
    post.save()
    
    izohlar = post.izohlar.all()
    
    if request.method == 'POST':
        if request.user.is_authenticated:
            forma = IzohQoshishForma(request.POST)
            if forma.is_valid():
                izoh = forma.save(commit=False)
                izoh.post = post
                izoh.foydalanuvchi = request.user
                izoh.save()
                messages.success(request, 'Izohingiz qo\'shildi!')
                return redirect('post_sahifasi', post_id=post.id)
        else:
            messages.warning(request, 'Izoh qoldirish uchun tizimga kiring!')
            return redirect('kirish')
    else:
        forma = IzohQoshishForma()
    
    kontekst = {
        'post': post,
        'izohlar': izohlar,
        'forma': forma,
    }
    
    return render(request, 'blog/post_sahifasi.html', kontekst)

def royxatdan_otish(request):
    if request.method == 'POST':
        forma = RoyxatdanOtishForma(request.POST)
        if forma.is_valid():
            forma.save()
            messages.success(request, "Muvaffaqiyatli ro'yxatdan o'tdingiz. Iltimos tizimga kiring.")
            return redirect('kirish')
    else:
        forma = RoyxatdanOtishForma()
    return render(request, 'blog/royxatdan_otish.html', {'forma': forma})


def kirish(request):
    if request.method == 'POST':
        foydalanuvchi_nomi = request.POST.get('foydalanuvchi_nomi')
        parol = request.POST.get('parol')
        foydalanuvchi = authenticate(request, username=foydalanuvchi_nomi, password=parol)
        
        if foydalanuvchi is not None:
            login(request, foydalanuvchi)
            messages.success(request, 'Xush kelibsiz!')
            return redirect('asosiy_sahifa')
        else:
            messages.error(request, 'Foydalanuvchi nomi yoki parol noto\'g\'ri!')
    
    return render(request, 'blog/kirish.html')

@login_required
def chiqish(request):
    logout(request)
    messages.success(request, 'Tizimdan chiqdingiz!')
    return redirect('asosiy_sahifa')

@login_required
def post_qoshish(request):
    if request.method == 'POST':
        forma = PostQoshishForma(request.POST, request.FILES)
        if forma.is_valid():
            post = forma.save(commit=False)
            post.muallif = request.user
            post.tasdiqlangan = False
            post.save()
            forma.save_m2m()
            messages.success(request, 'Postingiz administrator tomonidan ko\'rib chiqilishi uchun yuborildi!')
            return redirect('asosiy_sahifa')
    else:
        forma = PostQoshishForma()
    
    return render(request, 'blog/post_qoshish.html', {'forma': forma})
