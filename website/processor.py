

from contactAbout.models import ContactAbout
from home.models import SettingForm
from others.models import ImagesWebsite


def settingsInfo(request):
    setting=SettingForm.objects.all().first()
    contact=ContactAbout.objects.all().first()
    image = ImagesWebsite.objects.all().first()
    return {
        "setting_f":setting,
        "contact":contact,
        "image":image
    }