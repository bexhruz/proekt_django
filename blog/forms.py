from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from django.contrib.auth import password_validation
from .models import Post, Izoh

class RoyxatdanOtishForma(UserCreationForm):
    email = forms.EmailField(required=True, label='Elektron pochta')
    error_messages = {'password_mismatch': 'Parollar bir-biriga mos kelmadi.'}

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {'username': 'Foydalanuvchi nomi'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].label = 'Parol'
        self.fields['password2'].label = 'Parolni tasdiqlang'
        for field in self.fields.values():
            field.help_text = ''
            field.widget.attrs.update({'class': 'form-control'})
        self.fields['username'].error_messages = {
            'required': 'Foydalanuvchi nomi kiritilishi shart.',
            'unique': 'Bu foydalanuvchi nomi allaqachon mavjud.',
            'max_length': 'Foydalanuvchi nomi juda uzun.'
        }
        self.fields['email'].error_messages = {
            'required': 'Email kiritilishi shart.',
            'invalid': 'Email noto‘g‘ri formatda.',
            'unique': 'Bu email allaqachon ishlatilgan!'
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if username and User.objects.filter(username=username).exists():
            raise ValidationError('Bu foydalanuvchi nomi allaqachon mavjud.')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and User.objects.filter(email=email).exists():
            raise ValidationError('Bu email allaqachon ishlatilgan!')
        return email

    def clean(self):
        cleaned = super().clean()
        password1 = cleaned.get('password1')
        if password1:
            try:
                password_validation.validate_password(password1, user=None)
            except ValidationError:
                self.add_error('password1', ValidationError('Parol talablarga javob bermaydi.'))
        return cleaned

class PostQoshishForma(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['sarlavhasi', 'matni', 'rasm', 'bolimi', 'teglari']
        labels = {'sarlavhasi': 'Sarlavha', 'matni': 'Matn', 'rasm': 'Rasm', 'bolimi': "Bo'lim", 'teglari': 'Teglar'}
        widgets = {
            'sarlavhasi': forms.TextInput(attrs={'class': 'form-control'}),
            'matni': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'rasm': forms.FileInput(attrs={'class': 'form-control'}),
            'bolimi': forms.Select(attrs={'class': 'form-control'}),
            'teglari': forms.CheckboxSelectMultiple(),
        }

class IzohQoshishForma(forms.ModelForm):
    class Meta:
        model = Izoh
        fields = ['matni']
        labels = {'matni': 'Izoh'}
        widgets = {'matni': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Izohingizni yozing...'})}
