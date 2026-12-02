from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Specialty, Doctor, Patient
from AppointmentApp.admin import AppointmentInline


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {"fields": ("first_name", "last_name", "email")}),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    list_display = ("last_name", "first_name", "license_number", "phone")
    list_filter = ("specialties",)
    search_fields = ("license_number", "last_name", "first_name")
    ordering = ("last_name",)
    filter_horizontal = ("specialties",)

    fieldsets = UserAdmin.fieldsets + (
        ("Informations Médecin", {"fields": ("license_number", "phone", "specialties")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations Médecin", {"fields": ("first_name", "last_name", "email", "license_number", "phone", "specialties")}),
    )


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    list_display = ("last_name", "first_name", "national_id", "phone", "birth_date")
    search_fields = ("last_name", "first_name", "national_id")
    ordering = ("last_name",)
    inlines = [AppointmentInline]

    fieldsets = UserAdmin.fieldsets + (
        ("Informations Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations Patient", {"fields": ("first_name", "last_name", "email", "national_id", "phone", "birth_date")}),
    )
