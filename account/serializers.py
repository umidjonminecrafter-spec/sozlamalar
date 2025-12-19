from rest_framework import serializers
from .models import (
    SMSShablonTuri, SMSShablon, OnlinePBXSettings,
    TolovTizimi, PaymeSettings, ClickSettings, MidtransSettings,
    SMSProvayderSettings, UsumSettings, Xodim, IntegratsiyaSettings,
    ImtihonSettings, ChekSettings, HisobVaTolovSettings, LandingPage,
    Filial, Section, Admin, Talabaga_sms, Plt_tolov, Tolovtarix
)


class XodimSerializer(serializers.ModelSerializer):
    class Meta:
        model = Xodim
        fields = ['telefon','ism','lavozim','rol','jins']





class IntegratsiyaSettingsSerializer(serializers.ModelSerializer):
    """Integratsiya serializer"""
    class Meta:
        model = IntegratsiyaSettings
        fields = [
            'id', 'workly_client_id', 'workly_secret', 'workly_username',
            'workly_password', 'workly_faol', 'facebook_pixel',
            'telegram_bot_token', 'telegram_report_chat_id', 'yangilangan']


class ImtihonSettingsSerializer(serializers.ModelSerializer):
    """Imtihon serializer"""

    class Meta:
        model = ImtihonSettings
        fields = [
            'id', 'faol_talabalarni_hisobga_oling',
            'sinov_darsidagi_talabalarni_hisobga_oling',
            'arxivlangan_talabalarni_hisobga_oling',
            'muzlatilgan_talabalarni_hisobga_oling',
            'ochirilgan_talabalarni_hisobga_oling',
            'yangilangan'
        ]


class ChekSettingsSerializer(serializers.ModelSerializer):
    """Chek serializer"""

    class Meta:
        model = ChekSettings
        fields = '__all__'


class HisobVaTolovSettingsSerializer(serializers.ModelSerializer):
    """Hisob va to'lov serializer"""

    class Meta:
        model = HisobVaTolovSettings
        fields = '__all__'


class FilialSerializer(serializers.ModelSerializer):
    """Filial serializer"""

    class Meta:
        model = Filial
        fields = ['id', 'nomi', 'manzil', 'telefon', 'faol']


class SectionSerializer(serializers.ModelSerializer):
    """Section serializer"""

    class Meta:
        model = Section
        fields = ['id', 'nomi', 'tavsif']


class LandingPageSerializer(serializers.ModelSerializer):
    """Landing page serializer"""

    class Meta:
        model = LandingPage
        fields = [
            'id', 'nomi', 'slug', 'branch', 'branch_nomi',
            'section', 'section_nomi', 'source', 'source_nomi',
            'faol', 'yaratilgan'
        ]





class SMSShablonTuriSerializer(serializers.ModelSerializer):
    """SMS shablon turlari serializer"""

    class Meta:
        model = SMSShablonTuri
        fields = ['id', 'nomi', 'kod', 'tavsif', 'faol']


class SMSShablonSerializer(serializers.ModelSerializer):
    """SMS shablon serializer"""

    class Meta:
        model = SMSShablon
        fields = [
            'id', 'turi', 'turi_nomi', 'matn', 'faol',
            'balans_yetarli_emas', 'tolov_amalga_oshirildi',
            'talaba_guruhga_qoshildi', 'talaba_tugilgan_kuni',
            'talaba_darsda_ishtrok_etmadi',
            'yaratilgan', 'yangilangan'
        ]


class OnlinePBXSettingsSerializer(serializers.ModelSerializer):
    """OnlinePBX serializer"""

    class Meta:
        model = OnlinePBXSettings
        fields = ['id', 'domain', 'api_key', 'faol', 'yangilangan']


class TolovTizimiSerializer(serializers.ModelSerializer):

    class Meta:
        model = TolovTizimi
        fields = [
            'id', 'tizim', 'tizim_nomi', 'nomi',
            'merchant_id', 'service_id', 'secret_key',
            'qoshimcha_parametrlar', 'api_url', 'callback_url',
            'faol', 'test_rejim', 'yaratilgan', 'yangilangan'
        ]



class PaymeSettingsSerializer(serializers.ModelSerializer):
    """Payme serializer"""

    class Meta:
        model = PaymeSettings
        fields = [
            'id', 'merchant_id', 'kompaniya_havolasi',
            'sotuvchi_id', 'foydalanuvchi_nomi', 'parol',
            'faol', 'test_rejim', 'yangilangan'
        ]



class ClickSettingsSerializer(serializers.ModelSerializer):
    """Click serializer"""

    class Meta:
        model = ClickSettings
        fields = [
            'id', 'merchant_id', 'service_id', 'secret_key',
            'faol', 'test_rejim', 'yangilangan'
        ]



class MidtransSettingsSerializer(serializers.ModelSerializer):
    """Midtrans serializer"""

    class Meta:
        model = MidtransSettings
        fields = [
            'id', 'server_key', 'client_key',
            'faol', 'test_rejim', 'yangilangan'
        ]



class SMSProvayderSettingsSerializer(serializers.ModelSerializer):

    class Meta:
        model = SMSProvayderSettings
        fields = [
            'id', 'provayder', 'provayder_nomi',
            'playmobile_username', 'playmobile_password', 'playmobile_originator',
            'eskiz_email', 'eskiz_secret_key', 'eskiz_nickname',
            'faol', 'yangilangan'
        ]



class UsumSettingsSerializer(serializers.ModelSerializer):
    """Usum serializer"""

    class Meta:
        model = UsumSettings
        fields = [
            'id', 'service_id', 'merchant_id',
            'faol', 'test_rejim', 'yangilangan'
        ]
class AdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Admin
        fields = "__all__"



class Talabaga_smsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Talabaga_sms
        fields = "__all__"


class Plt_tolovSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plt_tolov
        fields = "__all__"

class TolovtarixSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tolovtarix
        fields = "__all__"