from django.urls import path
from .views import (SMSShablonTuriViewSet, SMSShablonViewSet,
                    OnlinePBXSettingsViewSet, TolovTizimiViewSet, PaymeSettingsViewSet,
                    ClickSettingsViewSet, MidtransSettingsViewSet, SMSProvayderSettingsViewSet,
                    UsumSettingsViewSet, XodimViewSet,
                    IntegratsiyaSettingsViewSet, ImtihonSettingsViewSet, ChekSettingsViewSet,
                    HisobVaTolovSettingsViewSet, FilialViewSet, SectionViewSet, LandingPageViewSet, AdminViewSet,
                    Talabaga_smsViewSet, Plt_tolovViewSet, TolovtarixViewSet
                    )

urlpatterns = [


    # Xodimlar (Users)
    path('xodimlar/', XodimViewSet.as_view({
        'get': 'list',
        'post': 'create'

    }), name='xodim-list'),

    path('xodimlar/<int:pk>/', XodimViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='xodim-detail'),

    # Integratsiya
    path('integratsiya/', IntegratsiyaSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='integratsiya-settings'),

    # Imtihonlar
    path('imtihon/', ImtihonSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='imtihon-settings'),

    # Chek
    path('chek/', ChekSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='chek-settings'),

    # Hisob va to'lovlar
    path('hisob-va-tolov/', HisobVaTolovSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='hisob-va-tolov-settings'),

    # Filiallar
    path('filiallar/', FilialViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='filial-list'),

    path('filiallar/<int:pk>/', FilialViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='filial-detail'),

    # Bo'limlar
    path('bolimlar/', SectionViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='section-list'),

    path('bolimlar/<int:pk>/', SectionViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='section-detail'),

    # Landing pages
    path('landing-pages/', LandingPageViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='landing-page-list'),

    path('landing-pages/<int:pk>/', LandingPageViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='landing-page-detail'),


    # SMS shablon turlari
    path('sms-shablon-turlari/', SMSShablonTuriViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='sms-shablon-turi-list'),

    path('sms-shablon-turlari/<int:pk>/', SMSShablonTuriViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='sms-shablon-turi-detail'),

    # SMS shablonlar
    path('sms-shablonlar/', SMSShablonViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='sms-shablon-list'),

    path('sms-shablonlar/<int:pk>/', SMSShablonViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='sms-shablon-detail'),

    path('sms-shablonlar/trigger-lar/', SMSShablonViewSet.as_view({
        'get': 'trigger_lar'
    }), name='sms-shablon-triggers'),

    # OnlinePBX
    path('onlinepbx/', OnlinePBXSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='onlinepbx-settings'),

    path('onlinepbx/test/', OnlinePBXSettingsViewSet.as_view({
        'post': 'test'
    }), name='onlinepbx-test'),

    # To'lov tizimlari
    path('tolov-tizimlari/', TolovTizimiViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='tolov-tizimi-list'),

    path('tolov-tizimlari/<int:pk>/', TolovTizimiViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='tolov-tizimi-detail'),

    # Payme
    path('payme/', PaymeSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='payme-settings'),

    # Click
    path('click/', ClickSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='click-settings'),

    # Midtrans
    path('midtrans/', MidtransSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='midtrans-settings'),

    # Usum
    path('usum/', UsumSettingsViewSet.as_view({
        'get': 'list',
        'put': 'update'
    }), name='usum-settings'),

    # SMS provayderlar
    path('sms-provayderlar/', SMSProvayderSettingsViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='sms-provayder-list'),

    path('sms-provayderlar/<int:pk>/', SMSProvayderSettingsViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='sms-provayder-detail'),

    path('sms-provayderlar/<int:pk>/test-sms/', SMSProvayderSettingsViewSet.as_view({
        'post': 'test_sms'
    }), name='sms-provayder-test'),
    path('admin/',AdminViewSet.as_view({
        'get': 'list',
        'post': 'create',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    })),

    path('talabaga_sms/', Talabaga_smsViewSet.as_view({
        'get': 'list',
        'post': 'create',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    })),
    path('plt_tolov/',Plt_tolovViewSet.as_view({
        'get': 'list',
        'post': 'create',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    })),
    path('tolovtarix/',TolovtarixViewSet.as_view({
        'get': 'list',
        'post': 'create',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }))

]