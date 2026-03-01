from django.shortcuts import render, get_object_or_404

from .models import Business, MachineCategory, MachineOption

def home(request):
    businesses = Business.objects.all()
    return render(request, 'home.html', {'businesses': businesses})


from django.shortcuts import render, get_object_or_404, redirect
from .models import Business, MachineCategory, MachineOption, Enquiry

def business_detail(request, business_id):
    business = get_object_or_404(Business, id=business_id)
    categories = MachineCategory.objects.filter(business=business).order_by('order')

    category_data = []
    for category in categories:
        options = MachineOption.objects.filter(category=category)
        category_data.append({
            'category': category,
            'options': options
        })

    total = 0

    if request.method == "POST":
        selected_options = request.POST.getlist('machine_option')

        for option_id in selected_options:
            option = MachineOption.objects.get(id=option_id)
            total += option.price

        Enquiry.objects.create(
            name=request.POST.get("name"),
            phone=request.POST.get("phone"),
            email=request.POST.get("email"),
            total_price=total
        )

        return render(request, 'success.html', {
            'total': total
        })

    return render(request, 'business_detail.html', {
        'business': business,
        'category_data': category_data,
        'total': total
    })