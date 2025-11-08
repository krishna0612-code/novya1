# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin
# from .models import CustomUser, ParentStudentLink

# # -------------------- Inline Relationship --------------------
# class StudentInline(admin.TabularInline):
#     model = ParentStudentLink
#     fk_name = "parent"
#     extra = 0
#     verbose_name = "Linked Student"
#     verbose_name_plural = "Linked Students"
#     readonly_fields = ("student",)

# class ParentInline(admin.TabularInline):
#     model = ParentStudentLink
#     fk_name = "student"
#     extra = 0
#     verbose_name = "Linked Parent"
#     verbose_name_plural = "Linked Parents"
#     readonly_fields = ("parent",)

# # -------------------- Custom User Admin --------------------
# @admin.register(CustomUser)
# class CustomUserAdmin(UserAdmin):
#     list_display = ('username', 'first_name', 'last_name', 'email', 'role', 'phone', 'is_active', 'is_staff')
#     list_filter = ('role', 'is_active', 'is_staff')
#     search_fields = ('username', 'email', 'first_name', 'last_name')
#     ordering = ('id',)
#     readonly_fields = ('date_joined', 'last_login')

#     fieldsets = (
#         (None, {'fields': ('username', 'password')}),
#         ('Personal Info', {'fields': ('first_name', 'last_name', 'email', 'phone')}),
#         ('Role Info', {'fields': ('role', 'parent_email')}),
#         ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
#         ('Important Dates', {'fields': ('last_login', 'date_joined')}),
#     )

#     add_fieldsets = (
#         (None, {
#             'classes': ('wide',),
#             'fields': ('username', 'first_name', 'last_name', 'email', 'phone', 'role', 'parent_email', 'password1', 'password2'),
#         }),
#     )

#     def get_inlines(self, request, obj=None):
#         """Show parent or student link inline based on role."""
#         if obj and obj.role == "parent":
#             return [StudentInline]
#         elif obj and obj.role == "student":
#             return [ParentInline]
#         return []

# # -------------------- Parent-Student Link Admin --------------------
# @admin.register(ParentStudentLink)
# class ParentStudentLinkAdmin(admin.ModelAdmin):
#     list_display = ('parent', 'student')
#     list_filter = ('parent__role', 'student__role')
#     search_fields = ('parent__username', 'student__username')



from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ("id", "username", "email", "first_name", "last_name", "role", "phone", "parent_email", "is_active")
    search_fields = ("username", "email", "role")
    list_filter = ("role", "is_active")

    fieldsets = UserAdmin.fieldsets + (
        ("Additional Info", {"fields": ("phone", "role", "parent_email")}),
    )
