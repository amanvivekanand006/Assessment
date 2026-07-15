from decimal import Decimal
from datetime import date

from django.test import TestCase

from App.models import (
    Location,
    SystemARecord,
    SystemBRecord,
)

from App.services.comparison_service import ComparisonService

class ComparisonServiceTest(TestCase):

        def setUp(self):
            self.location = Location.objects.create(
                location_id="LOC-101",
                org_id="ORG-A",
                location_name="Location 101",
            )

            self.service = ComparisonService()


        def test_missing_record(self):
            SystemARecord.objects.create(
                 record_id="REC-001",
                 location=self.location,
                 event_date=date.today(),
                category_code="CAT",
                actor_id="ACT001",
                base_value=Decimal("100"),
                adjustment=Decimal("10"),
                total_value=Decimal("110"),
                state="OPEN",
            )

            results = self.service.compare()

            self.assertEqual(len(results), 1)

            self.assertEqual(
                results[0]["reason"],
                "Missing in System B"
            )


        def test_invalid_reference(self):

                SystemBRecord.objects.create(
                    entry_id="ENT-001",
                    record_ref="REC-999",
                    location=self.location,
                    recorded_on=date.today(),
                    value=Decimal("100"),
                    label="Test",
                )
            
                results = self.service.compare()
            
                self.assertTrue(
            
                    any(
                        item["reason"] == "Invalid Reference"
                        for item in results
                    )
            
                )

        def test_duplicate_entry(self):
                SystemBRecord.objects.create(
                    entry_id="ENT-001",
                    record_ref="REC-100",
                    location=self.location,
                    recorded_on=date.today(),
                    value=Decimal("100"),
                    label="Test",
                )
            
                SystemBRecord.objects.create(
                    entry_id="ENT-002",
                    record_ref="REC-100",
                    location=self.location,
                    recorded_on=date.today(),
                    value=Decimal("100"),
                    label="Test",
                )
            
                results = self.service.compare()
            
                self.assertTrue(
            
                    any(
                        item["reason"] == "Duplicate Entry"
                        for item in results
                    )
            
                )

        def test_value_mismatch(self):
            SystemARecord.objects.create(
                record_id="REC-001",
                location=self.location,
                event_date=date.today(),
                category_code="CAT",
                actor_id="ACT001",
                base_value=Decimal("100"),
                adjustment=Decimal("0"),
                total_value=Decimal("100"),
                state="OPEN",
            )
        
            SystemBRecord.objects.create(
                entry_id="ENT-001",
                record_ref="REC-001",
                location=self.location,
                recorded_on=date.today(),
                value=Decimal("150"),
                label="Test",
            )
        
            results = self.service.compare()

            self.assertTrue(

                any(
                    item["reason"] == "Value Mismatch"
                    for item in results
                )

            )