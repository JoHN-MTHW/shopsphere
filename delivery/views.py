from django.shortcuts import render,redirect, get_object_or_404
from .forms import DeliverForm
from django.contrib.auth.models import User
from .models import DeliveryModel
# Create your views here.
def delivery(request):
    if request.method == 'POST':
        form = DeliverForm(request.POST)
        if form.is_valid():
            form.save()
        return render(request,'order_placed.html')
    
    # Use request.user directly, it is already a User instance (or AnonymousUser)
    context = {
        'form': DeliverForm(instance=request.user),
        'data': DeliveryModel.objects.filter(username=request.user)
    }

    return render(request,'delivery.html',context)


def update(request,pk):
    # Use get_object_or_404 to get a single instance, not a filter (which returns a list/QuerySet)
    data = get_object_or_404(DeliveryModel, id=pk)
    
    if request.method == 'POST':
        form = DeliverForm(request.POST, instance=data) # Pass instance to update it
        if form.is_valid():
            form.save()
        return redirect('delivery')
    context = {
        'form': DeliverForm(instance=data)
    }
    return render(request,'update_delivery.html',context)