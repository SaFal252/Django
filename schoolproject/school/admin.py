from django.contrib import admin
from .models import HR, student
from .models import Teacher
from .models import Book
# Register your models here.

admin.site.register(student)


class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name',  'salary', 'subject')
    search_fields =('name', 'salary', 'subject')
    list_filter = ('subject',)
    ordering =('name',)
admin.site.register(Teacher, TeacherAdmin)

class BookAdmin(admin.ModelAdmin):
    list_display = ('title','author')
    search_fields=('title', 'author','price','category')
    list_filter = ('category',)
    ordering = ('price',)
admin.site.register( Book, BookAdmin)

class HRAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'email', 'phone')
    search_fields = ('name', 'position', 'email', 'phone')
    list_filter = ('position',)
    ordering = ('name',)
admin.site.register(HR, HRAdmin)