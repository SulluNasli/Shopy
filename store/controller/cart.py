from django.shortcuts import redirect, render
from django.contrib import messages
from store.models import Product,Cart
from django.http.response import JsonResponse
from django.contrib.auth.decorators import login_required

def addtocart(request):
    if request.method=='POST':
        if request.user.is_authenticated:
            product_id=int(request.POST.get('product_id'))
            product_check=Product.objects.filter(id=product_id).first()
            if(product_check):
                if Cart.objects.filter(user=request.user, product_id=product_id).exists():
                    return JsonResponse({'status':'Product already in cart'})
                else:
                    prod_qty=int(request.POST.get('product_qty'))
                    if product_check.quantity>=prod_qty:
                        Cart.objects.create(user=request.user, product_id=product_id, product_qty=prod_qty)
                        return JsonResponse({'status':'Product added successfully'})
                    else:
                        return JsonResponse({'status':'only'+str(product_check.quantity)+'quantity available'})
            else:
                return JsonResponse({'status':'No such product found'})
        else:
            return JsonResponse({'status':'login to continue'})
    return redirect('/')

@login_required(login_url='loginpage')
def viewcart(request):
    if request.user.is_authenticated:
        user=request.user
        cart=Cart.objects.filter(user=user)
        context={'cart':cart}
        return render(request,'store/cart.html',context)
    else:
        return redirect('loginpage')


def updatecart(request):
    if request.method == 'POST':
        product_id = int(request.POST.get('product_id'))
        product_qty = request.POST.get('product_qty')

        if not product_id or not product_qty:
            return JsonResponse({'status': 'Missing data'}, status=400)

        try:
            product_id = int(product_id)
            product_qty = int(product_qty)
        except ValueError:
            return JsonResponse({'status': 'Invalid input'}, status=400)

        if product_qty < 1:
            return JsonResponse({'status': 'Quantity must be at least 1'}, status=400)

        if Cart.objects.filter(user=request.user, product_id=product_id).exists():
            cart = Cart.objects.get(product_id=product_id, user=request.user)
            cart.product_qty = product_qty
            cart.save()
            return JsonResponse({'status': 'updated successfully', 'new_qty': cart.product_qty})
        else:
            return JsonResponse({'status': 'Cart item not found'}, status=404)

    return JsonResponse({'status': 'Invalid method'}, status=405)

    #     if Cart.objects.filter(user=request.user, product_id=product_id):
    #         product_qty=int(request.POST.get('product_qty'))
    #         cart=Cart.objects.get(product_id=product_id,user=request.user)
    #         cart.product_qty=product_qty
    #         cart.save()
    #         return JsonResponse({
    #             'status': 'updated successfully',
    #             'product_qty': cart.product_qty
    #         })
    # return redirect('/')

def deletecartitem(request):
    if request.method == 'POST':
        product_id = int(request.POST.get('product_id'))
        if Cart.objects.filter(user=request.user, product_id=product_id).exists():
            cart_item = Cart.objects.get(product_id=product_id, user=request.user)
            cart_item.delete()
            return JsonResponse({'status': "Item removed from cart"})
        else:
            return JsonResponse({'status': "Item not found in cart"})