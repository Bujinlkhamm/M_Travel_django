
from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    # 1. list_display: Захиалга хийсэн хэрэглэгч, аялал, үнэ, төлөв
    list_display = ('user', 'destination', 'start_date', 'total_price', 'status')
    
    # 2. list_filter: Төлөв, эхлэх огноогоор шүүх
    list_filter = ('status', 'start_date')
    
    # 3. date_hierarchy: Эхлэх огноогоор дээд талд "он/сар/өдөр" шүүлтүүр гаргах (Bonus Configuration)
    date_hierarchy = 'start_date' 
    
    # 4. readonly_fields: total_price-ийг зөвхөн харах боломжтой болгох
    readonly_fields = ('total_price',) 
    
    # 5. fieldsets: Талбаруудыг бүлэглэж, цэгцтэй харагдуулах
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'destination', 'status')
        }),
        ('Booking Details', {
            'fields': ('start_date', 'number_of_people', 'total_price'),
            'description': 'Details about the booking including total price calculation.'
        }),
    )
