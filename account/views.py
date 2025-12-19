from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.response import Response
from .models import (
    SMSShablonTuri, SMSShablon, OnlinePBXSettings,
    TolovTizimi, PaymeSettings, ClickSettings, MidtransSettings,
    SMSProvayderSettings, UsumSettings, Xodim, IntegratsiyaSettings,
    ImtihonSettings, ChekSettings, HisobVaTolovSettings, LandingPage,
    Filial, Section, Admin, Talabaga_sms, Plt_tolov, Tolovtarix
)
from .serializers import (
    SMSShablonTuriSerializer, SMSShablonSerializer,
    OnlinePBXSettingsSerializer, TolovTizimiSerializer, PaymeSettingsSerializer,
    ClickSettingsSerializer, MidtransSettingsSerializer,
    SMSProvayderSettingsSerializer, UsumSettingsSerializer,
    XodimSerializer, IntegratsiyaSettingsSerializer,
    ImtihonSettingsSerializer, ChekSettingsSerializer,
    HisobVaTolovSettingsSerializer, LandingPageSerializer,
    FilialSerializer, SectionSerializer, AdminSerializer, Talabaga_smsSerializer, Plt_tolovSerializer,
    TolovtarixSerializer
)





class SMSShablonTuriViewSet(viewsets.ModelViewSet):
    """SMS shablon turlari"""
    queryset = SMSShablonTuri.objects.all()
    serializer_class = SMSShablonTuriSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['nomi','kod','tavsif','faol']
    ordering_fields = '__all__'
    ordering = ['-id']





class SMSShablonViewSet(viewsets.ModelViewSet):
    """SMS shablonlar"""
    queryset = SMSShablon.objects.select_related('turi').all()
    serializer_class = SMSShablonSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['turi','matn','faol']
    ordering_fields = '__all__'
    ordering = ['-id']




class OnlinePBXSettingsViewSet(viewsets.ModelViewSet):
    """OnlinePBX sozlamalari (singleton)"""
    queryset = OnlinePBXSettings.objects.all()
    serializer_class = OnlinePBXSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['domain','api_key']
    ordering_fields = '__all__'
    ordering = ['-id']




class TolovTizimiViewSet(viewsets.ModelViewSet):
    """To'lov tizimlari"""
    queryset = TolovTizimi.objects.all()
    serializer_class = TolovTizimiSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['tizim','nomi']
    ordering_fields = '__all__'
    ordering = ['-id']




class PaymeSettingsViewSet(viewsets.ModelViewSet):
    """Payme sozlamalari (singleton)"""
    queryset = PaymeSettings.objects.all()
    serializer_class = PaymeSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['merchant_id','parol']
    ordering_fields = '__all__'
    ordering = ['-id']




class ClickSettingsViewSet(viewsets.ModelViewSet):
    """Click sozlamalari (singleton)"""
    queryset = ClickSettings.objects.all()
    serializer_class = ClickSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['playmobile_username']
    ordering_fields = '__all__'
    ordering = ['-id']




class MidtransSettingsViewSet(viewsets.ModelViewSet):
    """Midtrans sozlamalari (singleton)"""
    queryset = MidtransSettings.objects.all()
    serializer_class = MidtransSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']




class SMSProvayderSettingsViewSet(viewsets.ModelViewSet):
    """SMS provayder sozlamalari"""
    queryset = SMSProvayderSettings.objects.all()
    serializer_class = SMSProvayderSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']




class UsumSettingsViewSet(viewsets.ModelViewSet):
    queryset = UsumSettings.objects.all()
    serializer_class = UsumSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']







class XodimViewSet(viewsets.ModelViewSet):
    queryset = Xodim.objects.all()
    serializer_class = XodimSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['telefon','ism','lavoim','rol','jins']
    ordering_fields = '__all__'
    ordering = ['-id']


class IntegratsiyaSettingsViewSet(viewsets.ModelViewSet):
    """Integratsiya sozlamalari (singleton)"""
    queryset = IntegratsiyaSettings.objects.all()
    serializer_class = IntegratsiyaSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']




class ImtihonSettingsViewSet(viewsets.ModelViewSet):
    """Imtihon sozlamalari (singleton)"""
    queryset = ImtihonSettings.objects.all()
    serializer_class = ImtihonSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']




class ChekSettingsViewSet(viewsets.ModelViewSet):
    """Chek sozlamalari (singleton)"""
    queryset = ChekSettings.objects.all()
    serializer_class = ChekSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']





class HisobVaTolovSettingsViewSet(viewsets.ModelViewSet):
    """Hisob va to'lov sozlamalari (singleton)"""
    queryset = HisobVaTolovSettings.objects.all()
    serializer_class = HisobVaTolovSettingsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']



class FilialViewSet(viewsets.ModelViewSet):
    """Filiallar CRUD"""
    queryset = Filial.objects.all()
    serializer_class = FilialSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']




class SectionViewSet(viewsets.ModelViewSet):
    """Bo'limlar CRUD"""
    queryset = Section.objects.all()
    serializer_class = SectionSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']


class LandingPageViewSet(viewsets.ModelViewSet):
    """Landing page'lar CRUD"""
    queryset = LandingPage.objects.select_related('branch', 'section', 'source').all()
    serializer_class = LandingPageSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']

class AdminViewSet(viewsets.ModelViewSet):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']


class Talabaga_smsViewSet(viewsets.ModelViewSet):
    queryset = Talabaga_sms.objects.all()
    serializer_class = Talabaga_smsSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']


class Plt_tolovViewSet(viewsets.ModelViewSet):
    queryset = Plt_tolov.objects.all()
    serializer_class = Plt_tolovSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']


class TolovtarixViewSet(viewsets.ModelViewSet):
    queryset = Tolovtarix.objects.all()
    serializer_class = TolovtarixSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = "__all__"
    ordering_fields = '__all__'
    ordering = ['-id']
