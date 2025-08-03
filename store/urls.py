from django.urls import path
from . import views
from store.controller import authview,cart,wishlist,checkout,order
urlpatterns = [
    path('',views.home,name='home'),
    path('collections',views.collections,name='collections'),
    path('collections/<slug:slug>/', views.collectionview, name='collectionview'),
    path('collections/<slug:cata_slug>/<slug:pdt_slug>',views.productview,name='productview'),

    path('register/',authview.register,name='register'),
    path('login/', authview.loginpage, name='loginpage'),
    path('logout/', authview.logoutpage, name='logoutpage'),

    path('add-to-cart/',cart.addtocart,name='add_to_cart' ),
    path('cart/',cart.viewcart,name='cart'),
    path('update-cart/', cart.updatecart, name='update_cart'),
    path('delete-cart-item/',cart.deletecartitem,name='delete_cart_item'),

    path('wishlist/',wishlist.index,name='wishlist'),
    path('add-to-wishlist/',wishlist.addtowishlist,name='add_to_wishlist'),
    path('delete-wishlist-item/', wishlist.deletewishlistitem, name='delete_wishlist_item'),

    path('checkout',checkout.index,name='checkout'),
    path('place-order',checkout.placeorder,name='placeorder'),
    path('proceed-to-pay/',checkout.razorpaycheck,name='proceed_to_pay'),

    path('order/',order.order_view,name='order'),
    path('view-order/<str:t_no>/',order.view_order,name='orderview'),
    ]