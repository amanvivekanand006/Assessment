from django.db import models


class Location(models.Model):
    location_id = models.CharField(max_length=30, unique=True)
    org_id = models.CharField(max_length=30)
    location_name = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "locations"
        ordering = ["location_id"]

    def __str__(self):
        return f"{self.location_name} ({self.org_id})"


class SystemARecord(models.Model):
    record_id = models.CharField(max_length=30, unique=True)

    location = models.ForeignKey(
        Location,
        on_delete=models.PROTECT,
        related_name="system_a_records"
    )

    event_date = models.DateField(null=True, blank=True)

    category_code = models.CharField(max_length=30)
    actor_id = models.CharField(max_length=30)

    base_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    adjustment = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    total_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    state = models.CharField(max_length=30)

    # Import Status
    is_valid = models.BooleanField(default=True)
    import_error = models.TextField(blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "system_a_records"
        ordering = ["record_id"]

    def __str__(self):
        return self.record_id


class SystemBRecord(models.Model):
    entry_id = models.CharField(max_length=30, unique=True)

    # This is NOT a ForeignKey because the assignment says
    # some record_ref values do not exist.
    record_ref = models.CharField(max_length=30)

    location = models.ForeignKey(
        Location,
        on_delete=models.PROTECT,
        related_name="system_b_records"
    )

    recorded_on = models.DateField(null=True, blank=True)

    value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    label = models.CharField(max_length=150)

    # Import Status
    is_valid = models.BooleanField(default=True)
    import_error = models.TextField(blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "system_b_records"
        ordering = ["entry_id"]

    def __str__(self):
        return self.entry_id