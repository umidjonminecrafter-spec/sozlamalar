from django.db import models
class Xodim(models.Model):
    ism = models.CharField(max_length=120,blank=True,null=True)
    telefon = models.CharField(max_length=20, unique=True)
    parol_text = models.CharField(max_length=100, blank=True)
    lavozim = models.CharField(max_length=100, blank=True)
    rol = models.CharField(max_length=50, blank=True, null=True)
    tugilgan_sana = models.DateField(null=True, blank=True)
    jins = models.CharField(max_length=100, blank=True ,null=True)
    foto = models.ImageField(upload_to='xodimlar/', null=True, blank=True)
    def __str__(self):
        return f"{self.telefon} {self.ism}"





class IntegratsiyaSettings(models.Model):
    """Integratsiyalar (Workly, Social Media, Telegram)"""
    # Workly
    workly_client_id = models.CharField(max_length=200, blank=True)
    workly_secret = models.CharField(max_length=200, blank=True)
    workly_username = models.CharField(max_length=100, blank=True)
    workly_password = models.CharField(max_length=100, blank=True)
    workly_faol = models.BooleanField(default=False)

    # Social Media
    facebook_pixel = models.TextField(blank=True)
    telegram_bot_token = models.CharField(max_length=200, blank=True)
    telegram_report_chat_id = models.CharField(max_length=100, blank=True, help_text="@gptdsbot")

    yangilangan = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.telegram_bot_token} {self.telegram_report_chat_id}"


class ImtihonSettings(models.Model):
    """Imtihon sozlamalari"""
    # Talabalar uchun
    faol_talabalarni_hisobga_oling = models.BooleanField(default=True, verbose_name="faol talabalarni hisobga oling")
    sinov_darsidagi_talabalarni_hisobga_oling = models.BooleanField(default=False,
                                                                    verbose_name="sinov darsidagi talabalarni hisobga oling")
    arxivlangan_talabalarni_hisobga_oling = models.BooleanField(default=False,
                                                                verbose_name="arxivlangan talabalarni hisobga oling")
    muzlatilgan_talabalarni_hisobga_oling = models.BooleanField(default=False,
                                                                verbose_name="muzlatilgan talabalarni hisobga oling")
    ochirilgan_talabalarni_hisobga_oling = models.BooleanField(default=False,
                                                               verbose_name="o'chirilgan talabalarni hisobga oling")

    yangilangan = models.DateTimeField(auto_now=True)
    def __str__(self):
        return str(self.muzlatilgan_talabalarni_hisobga_oling)


class ChekSettings(models.Model):
    """Chek sozlamalari (qaysi ma'lumotlarni yashirish)"""
    logotip_yashirish = models.BooleanField(default=False, verbose_name="Logotip")
    rasm_yashirish = models.BooleanField(default=False, verbose_name="Image fild")
    matn_yashirish = models.BooleanField(default=False, verbose_name="Text fild")
    tekshirish_raqami_yashirish = models.BooleanField(default=False, verbose_name="Tekshirish raqami")
    kompaniya_yashirish = models.BooleanField(default=False, verbose_name="Kompaniya")
    filial_yashirish = models.BooleanField(default=False, verbose_name="Filial")
    talaba_yashirish = models.BooleanField(default=False, verbose_name="Talaba")
    telefon_yashirish = models.BooleanField(default=False, verbose_name="Telefon")
    balans_yashirish = models.BooleanField(default=False, verbose_name="Balans")
    guruh_yashirish = models.BooleanField(default=False, verbose_name="Guruh")
    kurs_narxi_yashirish = models.BooleanField(default=False, verbose_name="Kurs narxi")
    oquvchi_yashirish = models.BooleanField(default=False, verbose_name="O'quvchi")
    turi_yashirish = models.BooleanField(default=False, verbose_name="Turi")
    tolov_miqdori_yashirish = models.BooleanField(default=False, verbose_name="To'lov miqdori")
    sana_yashirish = models.BooleanField(default=False, verbose_name="Sana")
    xodim_yashirish = models.BooleanField(default=False, verbose_name="Xodim")
    vaqt_yashirish = models.BooleanField(default=False, verbose_name="Vaqt")

    yangilangan = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.sana_yashirish)


class HisobVaTolovSettings(models.Model):
    """Hisob va to'lovlar sozlamalari"""
    # Usum sozlamalari
    usum_sozlamalari = models.CharField(max_length=100, blank=True, verbose_name="Usum sozlamalari")
    talabalar_uchun_tolov_rejimi = models.CharField(max_length=100, blank=True,
                                                    verbose_name="Talabalar uchun to'lov rejimi")

    # Salary Settings
    ish_haqi_sinov_darsidagi_talabalarni_hisobga_olmang = models.BooleanField(default=False)
    ish_haqi_arxivlangan_talabalarni_hisobga_olmang = models.BooleanField(default=False)
    ish_haqi_talaba_chegirmasini_hisobga_oling = models.BooleanField(default=False)

    # New Salary Settings
    oquvchining_maoshida_oquvchi_chegirmasini_hisobga_oling = models.BooleanField(default=False)
    arxivlangan_oquvchilarga_maosh_hisoblag = models.BooleanField(default=False)

    maosh_hisoblashda_0_summalarini_yashirish = models.BooleanField(default=False)
    oquvchining_maoshini_davomatga_ulang = models.BooleanField(default=False)

    faaqtgina_guruh_ustozi_belgilagan_davomatlarga_maosh_hisoblash = models.BooleanField(default=False)

    faaqtgina_oquvchi_kelgan_darslarga_maosh_hisoblash = models.BooleanField(default=False)

    sinov_darsi_holatidagi_oquvchilar_uchun_maosh_hisoblash = models.BooleanField(default=False)
    muzlatilgan_oquvchilarni_hisobga_olish = models.BooleanField(default=False)

    # Others
    oquvchilarga_talabalar_SMS_yuborishga_ruxsat_bering = models.BooleanField(default=False)
    oquvchilarga_talabalar_malumotlarini_yashirish = models.BooleanField(default=False)
    oquvchilar_davomatn_faqat_dars_davomida_belgilash = models.BooleanField(default=False)
    jadval_guruhlarni_bitta_kabinet_oquvchi_bilan_kesib_otishga_ruxsat_bering = models.BooleanField(default=False)
    guruh_balansini_korisatish = models.BooleanField(default=False)

    yangilangan = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.usum_sozlamalari


class LandingPage(models.Model):
    """Landing page'lar"""
    nomi = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    branch = models.CharField(max_length=100,null=True, blank=True)
    section = models.CharField(max_length=100, null=True, blank=True)


    faol = models.BooleanField(default=True)
    yaratilgan = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.nomi


class Filial(models.Model):
    """Filiallar"""
    nomi = models.CharField(max_length=200)
    manzil = models.TextField(blank=True)
    telefon = models.CharField(max_length=20, blank=True)
    faol = models.BooleanField(default=True)

    def __str__(self):
        return self.nomi


class Section(models.Model):
    """Bo'limlar"""
    nomi = models.CharField(max_length=200)
    tavsif = models.TextField(blank=True)



    """Umumiy sozlamalar (faqat 1 ta yozuv)"""
    kompaniya_nomi = models.CharField(max_length=200, default='Itbooster')
    kompaniya_turi = models.CharField(max_length=100, blank=True)

    # Logotip
    logotip = models.ImageField(upload_to='logotiplar/', null=True, blank=True)

    # Landing page
    shakl_rasm = models.ImageField(upload_to='shakl_rasmlar/', null=True, blank=True)
    forma_matni = models.TextField(blank=True)
    forma_success_matni = models.TextField(blank=True)
    shaxsiy_css = models.TextField(blank=True, help_text="Formaga shaxsiy CSS qo'shish")

    yangilangan = models.DateTimeField(auto_now=True)



    def __str__(self):
        return self.nomi




class SMSShablonTuri(models.Model):
    """SMS shablon turlari"""
    nomi = models.CharField(max_length=100, unique=True)
    kod = models.CharField(max_length=50, unique=True)  # oldidan_tolov_haqida, balans_yetarli, va h.k.
    tavsif = models.TextField(blank=True)
    faol = models.BooleanField(default=True)


    def __str__(self):
        return self.nomi


class SMSShablon(models.Model):
    """Auto-SMS shablonlari"""
    turi = models.CharField(max_length=120)
    matn = models.CharField(max_length=200, blank=True,null=True)
    faol = models.BooleanField(default=True)

    # Trigger sozlamalari
    balans_yetarli_emas = models.BooleanField(default=False)
    tolov_amalga_oshirildi = models.BooleanField(default=False)
    talaba_guruhga_qoshildi = models.BooleanField(default=False)
    talaba_tugilgan_kuni = models.BooleanField(default=False)
    talaba_darsda_ishtrok_etmadi = models.BooleanField(default=False)

    yaratilgan = models.DateTimeField(auto_now_add=True)
    yangilangan = models.DateTimeField(auto_now=True)



    def __str__(self):
        return f"{self.turi.nomi} - {self.matn[:50]}..."


class OnlinePBXSettings(models.Model):
    """OnlinePBX integratsiyasi"""
    domain = models.CharField(max_length=200, help_text="pbx00000.onpbx.ru")
    api_key = models.CharField(max_length=200)
    faol = models.BooleanField(default=False)

    yangilangan = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.domain


class TolovTizimi(models.Model):


    tizim = models.CharField(max_length=20,blank=True,null=True)
    nomi = models.CharField(max_length=100)

    # Asosiy ma'lumotlar
    merchant_id = models.CharField(max_length=200, blank=True)
    service_id = models.CharField(max_length=200, blank=True)
    secret_key = models.CharField(max_length=200, blank=True)

    # Qo'shimcha parametrlar (JSON)
    qoshimcha_parametrlar = models.JSONField(default=dict, blank=True)

    # API endpoints
    api_url = models.CharField(max_length=200, blank=True,null=True)
    callback_url = models.URLField(blank=True)

    faol = models.BooleanField(default=False)
    test_rejim = models.BooleanField(default=True)

    yaratilgan = models.DateTimeField(auto_now_add=True)
    yangilangan = models.DateTimeField(auto_now=True)



    def __str__(self):
        return self.nomi


class PaymeSettings(models.Model):
    """Payme sozlamalari"""
    merchant_id = models.CharField(max_length=100)
    kompaniya_havolasi = models.URLField(help_text="https://api.modme.uz/v1/payme_billing/7535")
    sotuvchi_id = models.CharField(max_length=100, help_text="Identifikator prodavtsa Paycom")
    foydalanuvchi_nomi = models.CharField(max_length=100, help_text="Имя пользователя Paycom")
    parol = models.CharField(max_length=100, help_text="пароль Paycom")

    faol = models.BooleanField(default=False)
    test_rejim = models.BooleanField(default=True)
    yangilangan = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.foydalanuvchi_nomi


class ClickSettings(models.Model):
    """Click sozlamalari"""
    merchant_id = models.CharField(max_length=100)
    service_id = models.CharField(max_length=100)
    secret_key = models.CharField(max_length=200)

    faol = models.BooleanField(default=False)
    test_rejim = models.BooleanField(default=True)
    yangilangan = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.service_id


class MidtransSettings(models.Model):
    """Midtrans sozlamalari (Indonesia)"""
    server_key = models.CharField(max_length=200, help_text="MIDTRANS SERVER KEY")
    client_key = models.CharField(max_length=200, help_text="MIDTRANS CLIENT KEY")

    faol = models.BooleanField(default=False)
    test_rejim = models.BooleanField(default=True)
    yangilangan = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.server_key


class SMSProvayderSettings(models.Model):


    provayder = models.CharField(max_length=20,blank=True,null=True)

    # PlayMobile
    playmobile_username = models.CharField(max_length=100, blank=True)
    playmobile_password = models.CharField(max_length=100, blank=True)
    playmobile_originator = models.CharField(max_length=20, default='3700', blank=True)

    # Eskiz
    eskiz_email = models.EmailField(blank=True)
    eskiz_secret_key = models.CharField(max_length=200, blank=True)
    eskiz_nickname = models.CharField(max_length=100, blank=True)

    faol = models.BooleanField(default=False)
    yangilangan = models.DateTimeField(auto_now=True)



    def __str__(self):
        return self.get_provayder_display()


class UsumSettings(models.Model):
    """Usum (Uzum Bank) to'lov tizimi sozlamalari"""
    service_id = models.CharField(max_length=100)
    merchant_id = models.CharField(max_length=100)

    faol = models.BooleanField(default=False)
    test_rejim = models.BooleanField(default=True)
    yangilangan = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.service_id


class Admin(models.Model):
    telefon = models.CharField(max_length=20,blank=True,null=True)
    lavozimi = models.CharField(max_length=100,blank=True,null=True)
    tugilgan = models.CharField(max_length=100,blank=True,null=True)
    rol = models.CharField(max_length=100,blank=True,null=True)
    filiallar = models.CharField(max_length=100,blank=True,null=True)
    rasm = models.ImageField(blank=True,null=True)

    def __str__(self):
        return self.telefon


class Talabaga_sms(models.Model):
    sms = models.CharField(max_length=1000,blank=True,null=True)
    def __str__(self):
        return self.sms



class Plt_tolov(models.Model):
    davr = models.CharField(max_length=20,blank=True,null=True)
    def __str__(self):
        return self.davr
class Tolovtarix(models.Model):
    sana = models.CharField(max_length=20,blank=True,null=True)
    jami = models.CharField(max_length=20,blank=True,null=True)
    def __str__(self):
        return self.sana

