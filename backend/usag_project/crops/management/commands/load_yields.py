# crops/management/commands/load_yields.py
import os, pandas as pd
from django.core.management.base import BaseCommand
from crops.models import CropYield

class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument("--path", default="/home/robinsonc6/data/agriculture/")

    def handle(self, *args, **opts):
        for f in os.listdir(opts["path"]):
            if not f.endswith(".csv"):
                continue
            state, crop = f.removesuffix(".csv").split("_")[0], f.removesuffix(".csv").rsplit("_", 1)[1]
            df = pd.read_csv(os.path.join(opts["path"], f), index_col=0)
            rows = [
                CropYield(crop=crop, state=state,
                          county=r.county_name.replace("'s", "s").title() + " County",
                          year=r.year, yield_sum=r.value_sum, yield_mean=r.value_mean,
                          yield_min=r.value_min, yield_max=r.value_max)
                for r in df.itertuples()
            ]
            CropYield.objects.bulk_create(rows, batch_size=500)