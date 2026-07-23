from django.core.management.base import BaseCommand
import pandas as pd
import os

from records.models import (
    BirthCount,
    DeathCount,
    GramPanchayat,
    Municipality,
    MunicipalCorporation,
)


def to_int(value):
    if pd.isna(value):
        return 0
    try:
        return int(value)
    except:
        return 0


class Command(BaseCommand):
    help = "Import Birth & Death Data"

    def handle(self, *args, **kwargs):
        file_path = os.path.join(
            os.getcwd(),
            "data",
            "BirthDeathData.xlsx"
        )

        # ==========================
        # LOAD EXCEL SHEETS
        # ==========================
        birth_df = pd.read_excel(file_path, sheet_name="BIRTH COUNT")
        death_df = pd.read_excel(file_path, sheet_name="DEATH_COUNT")
        gp_df = pd.read_excel(file_path, sheet_name="GRAM PANCHAYAT")
        municipality_df = pd.read_excel(file_path, sheet_name="MUNICIPALITY")
        corporation_df = pd.read_excel(file_path, sheet_name="MUNICIPAL CORPORATIN")

        # ==========================
        # DELETE OLD DATA
        # ==========================
        BirthCount.objects.all().delete()
        DeathCount.objects.all().delete()
        GramPanchayat.objects.all().delete()
        Municipality.objects.all().delete()
        MunicipalCorporation.objects.all().delete()

        self.stdout.write("Old Data Deleted")

        # ==========================
        # DISTRICT BIRTH
        # ==========================
        for _, row in birth_df.iterrows():
            if pd.isna(row["DISTRICT"]):
                continue

            BirthCount.objects.create(
                district=str(row["DISTRICT"]).strip(),
                total=to_int(row["DISTRICT WISE BIRTH COUNT"]),
                male=to_int(row["MALE"]),
                female=to_int(row["FEMALE"]),
            )

        # ==========================
        # DISTRICT DEATH
        # ==========================
        for _, row in death_df.iterrows():
            if pd.isna(row["DISTRICT"]):
                continue

            DeathCount.objects.create(
                district=str(row["DISTRICT"]).strip(),
                total=to_int(row["DISTRICT WISE DEATH COUNT"]),
                male=to_int(row["MALE"]),
                female=to_int(row["FEMALE"]),
            )

        # ==========================
        # GRAM PANCHAYAT
        # ==========================
        for _, row in gp_df.iterrows():
            if pd.isna(row["GRAM PANCHAYAT NAME"]):
                continue

            GramPanchayat.objects.create(
                district=str(row["DISTRICT"]).strip(),
                name=str(row["GRAM PANCHAYAT NAME"]).strip(),
                birth_total=to_int(row["BIRTH COUNT"]),
                birth_male=to_int(row["MALE"]),
                birth_female=to_int(row["FEMALE"]),
                death_total=to_int(row["DEATH COUNT"]),
                death_male=to_int(row["MALE.1"]),
                death_female=to_int(row["FEMALE.1"]),
            )

        # ==========================
        # MUNICIPALITY
        # ==========================
        for _, row in municipality_df.iterrows():
            if pd.isna(row[" MUNICIPALITY NAME"]):
                continue

            Municipality.objects.create(
                district=str(row["DISTRICT"]).strip(),
                name=str(row[" MUNICIPALITY NAME"]).strip(),
                birth_total=to_int(row["BIRTH COUNT"]),
                birth_male=to_int(row["MALE"]),
                birth_female=to_int(row["FEMALE"]),
                death_total=to_int(row["DEATH COUNT"]),
                death_male=to_int(row["MALE.1"]),
                death_female=to_int(row["FEMALE.1"]),
            )

        # ==========================
        # MUNICIPAL CORPORATION
        # ==========================
        for _, row in corporation_df.iterrows():
            if pd.isna(row["MUNICIPAL CORPORATIN NAME"]):
                continue

            MunicipalCorporation.objects.create(
                district=str(row["DISTRICT"]).strip(),
                name=str(row["MUNICIPAL CORPORATIN NAME"]).strip(),
                birth_total=to_int(row["BIRTH COUNT"]),
                birth_male=to_int(row["MALE"]),
                birth_female=to_int(row["FEMALE"]),
                death_total=to_int(row["DEATH COUNT"]),
                death_male=to_int(row["MALE.1"]),
                death_female=to_int(row["FEMALE.1"]),
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\n=========================================\n"
                " COMPLETE DATA IMPORTED SUCCESSFULLY\n"
                "=========================================\n"
            )
        )