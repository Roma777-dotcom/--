from django.shortcuts import render
from datetime import datetime, timedelta

def programmer_day(request):
    current_year = datetime.now().year
    day_of_year = 256
    
    programmer_date = datetime(current_year, 1, 1) + timedelta(days=day_of_year - 1)
    
    return render(request, 'programmer_day_app/index.html', {
        'programmer_date': programmer_date,
        'current_year': current_year,
        'day_of_year': day_of_year
    })
