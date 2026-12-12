# crops/models.py
class CropYield(models.Model):
    CROP_CHOICES = [("CORN", "Corn"), ("OATS", "Oats"),
                    ("BARLEY", "Barley"), ("SOYBEANS", "Soybeans")]
    crop = models.CharField(max_length=20, choices=CROP_CHOICES)
    state = models.CharField(max_length=2)
    county = models.CharField(max_length=50)
    year = models.IntegerField()
    yield_sum = models.FloatField()
    yield_mean = models.FloatField()
    yield_min = models.FloatField()
    yield_max = models.FloatField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["crop", "state", "county", "year"],
                name="unique_crop_county_year")
        ]