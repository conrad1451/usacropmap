# crops/views.py
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Avg
from .models import CropYield

@api_view(["GET"])
def yields(request):
    qs = CropYield.objects.all()
    for p in ("crop", "state", "county"):
        if v := request.query_params.get(p):
            qs = qs.filter(**{f"{p}__iexact": v})
    if y := request.query_params.get("year_from"):
        qs = qs.filter(year__gte=int(y))
    # aggregation keeps the JSON payload small: one row per year/crop
    data = (qs.values("crop", "year")
              .annotate(avg_yield=Avg("yield_mean"))
              .order_by("year"))
    return Response(list(data))