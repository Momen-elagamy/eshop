from django.utils.translation import gettext as _
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Currency

@api_view(['GET'])
def switch_currency(request, code):
    try:
        currency = Currency.objects.get(code=code.upper())
        request.session['currency'] = currency.code  # حفظ العملة في الجلسة
        return Response({"message": _("Currency switched successfully"), "currency": currency.code})
    except Currency.DoesNotExist:
        return Response({"error": _("Currency not found")}, status=404)
