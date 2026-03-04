from django.shortcuts import render

def multiplication_table(request):
    table = []
    for i in range(1, 11):
        row = [i * j for j in range(1, 11)]
        table.append(row)
    return render(request, 'multiplication_app/table.html', {'table': table})
