from django.db.models import Count
from App.models import SystemARecord, SystemBRecord
import re

class ComparisonService:

    def compare(self, reason=None, sort=None, org=None):
        disagreements = []

        self.find_missing_in_system_b(disagreements)
        self.find_invalid_references(disagreements)
        self.find_duplicate_entries(disagreements)
        self.find_value_mismatches(disagreements)

        if reason:
            disagreements = [
                item
                for item in disagreements
                if item["reason"].lower() == reason.lower()
            ]

        if sort:
            reverse = False
            if sort.startswith("-"):
                reverse = True
                sort = sort[1:]
            disagreements.sort(
                key=lambda item: item.get(sort) or 0,
                reverse=reverse,
            )

        if org:
            disagreements = [
                item
                for item in disagreements
                if item.get("organization") and item["organization"].lower() == org.lower()
            ]
        
        return disagreements
    



    def normalize_record_id(self, record_id):

        if not record_id:
            return ""
    
        record_id = record_id.upper()
    
        record_id = re.sub(r"\s+", "", record_id)
    
        record_id = record_id.replace("-", "")
    
        return record_id


    def find_missing_in_system_b(self, disagreements):

        system_b_refs = {
            self.normalize_record_id(record.record_ref)
            for record in SystemBRecord.objects.all()
        }
    
        for record in SystemARecord.objects.all():
    
            if self.normalize_record_id(record.record_id) not in system_b_refs:
    
                disagreements.append({
                    "record_id": record.record_id,
                    "reason": "Missing in System B",
                    "system_a_value": float(record.total_value) if record.total_value is not None else None,
                    "system_b_value": None,
                    "location": record.location.location_name,
                    "organization": record.location.org_id,
                })


    def find_invalid_references(self, disagreements):

        system_a_ids = {
            self.normalize_record_id(record.record_id)
            for record in SystemARecord.objects.all()
            }
        
        for record in SystemBRecord.objects.all():
        
            if self.normalize_record_id(record.record_ref) not in system_a_ids:
        
                disagreements.append({
                    "record_id": record.record_ref,
                    "reason": "Invalid Reference",
                    "system_a_value": None,
                    "system_b_value": float(record.value) if record.value is not None else None,
                    "location": record.location.location_name,
                    "organization": record.location.org_id,
                })


    def find_duplicate_entries(self, disagreements):

        counts = {}
    
        for record in SystemBRecord.objects.all():
    
            normalized = self.normalize_record_id(
                record.record_ref
            )
    
            counts[normalized] = counts.get(normalized, 0) + 1
    
        for normalized_id, count in counts.items():
    
            if count > 1:
    
                disagreements.append({
                    "record_id": normalized_id,
                    "reason": "Duplicate Entry",
                    "system_a_value": None,
                    "system_b_value": None,
                    "location": None,
                    "organization": None,
                })


    def find_value_mismatches(self, disagreements):

        for a_record in SystemARecord.objects.all():
    
            b_records = [
                record
                for record in SystemBRecord.objects.all()
                if self.normalize_record_id(record.record_ref)
                ==
                self.normalize_record_id(a_record.record_id)
            ]
    
            if len(b_records) == 0:
                continue
    
            if len(b_records) > 1:
                continue
    
            b_record = b_records[0]
    
            if b_record.value is None:
                continue
    
            if a_record.total_value != b_record.value:
    
                disagreements.append({
                    "record_id": a_record.record_id,
                    "reason": "Value Mismatch",
                    "system_a_value": float(a_record.total_value)if a_record.total_value is not None else None,
                    "system_b_value": float(b_record.value)if b_record.value is not None else None,
                    "location": a_record.location.location_name,
                    "organization": a_record.location.org_id,
                })