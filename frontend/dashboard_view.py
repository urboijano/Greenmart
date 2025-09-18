from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def dashboard(request):
    # You can add real data here later
    context = {
        'sales_total': 8619.86,
        'sales_target': 800.80,
        'avg_sales_target': 61.34,
        'avg_items_per_sale': 8,
        'avg_sale_value': 48.68,
        'avg_items_value': 2.8,
        'transfers': [
            {'product': 'Beats StudioPro', 'qty': 20, 'from': 'Texas warehouse', 'to': 'IT Dept.'}
        ],
        'purchase_orders': [
            {'desc': '6 dispatched orders', 'items': ['Headphones', 'Monitor', 'Keyboard']}
        ]
    }
    return render(request, 'dashboard.html', context)
