from django.shortcuts import redirect, render
from django.contrib import messages
from store.models import Product, Wishlist
from django.http.response import JsonResponse
from django.contrib.auth.decorators import login_required

@login_required(login_url='loginpage')
def index(request):
    wishlist=Wishlist.objects.filter(user=request.user)
    context={'wishlist':wishlist}
    return render(request,'store/wishlist.html',context)

def addtowishlist(request):
    if request.method=='POST':
        if request.user.is_authenticated:
            product_id=int(request.POST.get('product_id'))
            product_check=Product.objects.get(id=product_id)
            if (product_check):
                if Wishlist.objects.filter(user=request.user, product_id=product_id).exists():
                    return JsonResponse({'status': 'Product already in wishlist'})
                else:
                    Wishlist.objects.create(user=request.user, product_id=product_id)
                    return JsonResponse({'status': 'Product added successfully'})
            else:
                return JsonResponse({'status': 'No such product found'})
        else:
            return JsonResponse({'status': 'login to continue'})
    return redirect('/')



@login_required(login_url='loginpage')



def deletewishlistitem(request):
    if request.method == 'POST':
        try:
            product_id = int(request.POST.get('product_id'))
            wishlist_item = Wishlist.objects.get(user=request.user, product_id=product_id)
            wishlist_item.delete()
            return JsonResponse({'status': "Item removed from wishlist."})
        except Wishlist.DoesNotExist:
            return JsonResponse({'status': "Item not found in wishlist."}, status=404)
        except (ValueError, TypeError):
            return JsonResponse({'status': "Invalid product ID."}, status=400)
        except Exception as e:
            return JsonResponse({'status': f"An error occurred: {str(e)}"}, status=500)
    else:
        return JsonResponse({'status': "Invalid request method."}, status=405)

