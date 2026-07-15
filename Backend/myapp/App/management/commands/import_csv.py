from pathlib import Path
import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from decimal import Decimal, InvalidOperation
from App.models import *

class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        BASE_DIR = Path(__file__).resolve().parents[4]
        print("this is the base dir",BASE_DIR)

#-------------------location records ----------------------------------------------------
        # csv_path = BASE_DIR/ "myapp" / "csv_files" / "locations.csv"

        # print("this is the file path",csv_path)
        # print("checking the file exists or not",csv_path.exists())

        # with open(csv_path, newline="", encoding="utf-8") as file:

        #     reader = csv.DictReader(file)

        #     for row in reader:
        #         location, created = Location.objects.update_or_create(
        #         location_id=row["location_id"],
        #         defaults={
        #             "org_id": row["org_id"],
        #             "location_name": row["location_name"],
        #         }
        #     )
        
        #     if created:
        #         print(f"Created: {location.location_id}")
        #     else:
        #         print(f"Updated: {location.location_id}")
        






#-------------------system a records ----------------------------------------------------
        # system_a_path = BASE_DIR / "myapp" / "csv_files" / "system_a.csv"

        # with open(system_a_path, newline="", encoding="utf-8") as file:
        
        #     reader = csv.DictReader(file)
        
        #     for row in reader:
        
        #         errors = []
        
        #         location = Location.objects.get(
        #             location_id=row["location_id"]
        #         )
        
        #         try:
        #             event_date = datetime.strptime(
        #                 row["event_date"],
        #                 "%Y-%m-%d"
        #             ).date()
        #         except ValueError:
        #             event_date = None
        #             errors.append("Invalid event_date")
        
        #         try:
        #             base_value = Decimal(row["base_value"])
        #         except InvalidOperation:
        #             base_value = None
        #             errors.append("Invalid base_value")
        
        #         try:
        #             adjustment = Decimal(row["adjustment"])
        #         except InvalidOperation:
        #             adjustment = None
        #             errors.append("Invalid adjustment")
        
        #         try:
        #             total_value = Decimal(row["total_value"])
        #         except InvalidOperation:
        #             total_value = None
        #             errors.append("Invalid total_value")
        
        #         SystemARecord.objects.update_or_create(
        #             record_id=row["record_id"],
        #             defaults={
        #                 "location": location,
        #                 "event_date": event_date,
        #                 "category_code": row["category_code"],
        #                 "actor_id": row["actor_id"],
        #                 "base_value": base_value,
        #                 "adjustment": adjustment,
        #                 "total_value": total_value,
        #                 "state": row["state"],
        #                 "is_valid": len(errors) == 0,
        #                 "import_error": ", ".join(errors),
        #             }
        #         )
        
        #         print(f"Imported {row['record_id']}")




#-------------------system b records ----------------------------------------------------
        system_b_path = BASE_DIR / "myapp" / "csv_files" / "system_b.csv"

        with open(system_b_path, newline="", encoding="utf-8") as file:
        
           reader = csv.DictReader(file)
        
           for row in reader:
        
               errors = []
        
               location = Location.objects.filter(
                   location_id=row["location_id"]
               ).first()
        
               if location is None:
                   print(f"Location {row['location_id']} not found")
                   continue
        
               try:
                   recorded_on = datetime.strptime(
                       row["recorded_on"],
                       "%Y-%m-%d"
                   ).date()
               except ValueError:
                   recorded_on = None
                   errors.append("Invalid recorded_on")
        
               try:
                   value = Decimal(row["value"])
               except InvalidOperation:
                   value = None
                   errors.append("Invalid value")
        
               SystemBRecord.objects.update_or_create(
                   entry_id=row["entry_id"],
                   defaults={
                       "record_ref": row["record_ref"],
                       "location": location,
                       "recorded_on": recorded_on,
                       "value": value,
                       "label": row["label"],
                       "is_valid": len(errors) == 0,
                       "import_error": ", ".join(errors),
                   }
               )
        
               print(f"Imported {row['entry_id']}")