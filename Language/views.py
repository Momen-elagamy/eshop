from django.http import HttpResponse
from django.utils.translation import gettext as _

def my_view(request):
    message = _("This is a translated message.")
    return HttpResponse(message)
