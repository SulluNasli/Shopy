$(document).ready(function () {
    console.log("custom.js loaded");

    $('.increment-btn').click(function (e) {
        e.preventDefault();
        let qtyInput = $(this).closest('.product_data').find('.qty-input');
        let currentVal = parseInt(qtyInput.val(), 10);

        if (!isNaN(currentVal) && currentVal < parseInt(qtyInput.attr('max'))) {
            qtyInput.val(currentVal + 1);
        }
    });

    $('.decrement-btn').click(function (e) {
        e.preventDefault();
        let qtyInput = $(this).closest('.product_data').find('.qty-input');
        let currentVal = parseInt(qtyInput.val(), 10);

        if (!isNaN(currentVal) && currentVal > 1) {
            qtyInput.val(currentVal - 1);
        }
    });


    // Add to cart button

    $('.addtocartbtn').click(function (e) {
        e.preventDefault();
                // Extract values
        var product_id = $(this).closest('.product_data').find('.product_id').val();
        var prod_qty =  $(this).closest('.product_data').find('.qty-input').val();
        var token=$('input[name=csrfmiddlewaretoken]').val();

        $.ajax({
            method: "POST",
            url: "/add-to-cart/",
            data: {
                'product_id': product_id,
                'product_qty': prod_qty,
                csrfmiddlewaretoken: token
            },
            success: function (response) {
                console.log(response);
                alertify.success(response.status);
            },
            error: function (xhr, status, error) {
                console.error("Error:", error);
                alertify.error("Something went wrong while adding to cart.");
            }
        });
    });
//update cart

    $('.update-cart-btn').click(function (e) {
    e.preventDefault();

    var $this = $(this).closest('.product_data');

    var product_id = $this.find('.product_id').val();
    var product_qty = $this.find('.qty-input').val();
    var token = $('input[name=csrfmiddlewaretoken]').val();

    console.log("Product ID:", product_id);  // For debug
    console.log("Qty:", product_qty);

    $.ajax({
        method: "POST",
        url: "/update-cart/",
        data: {
            'product_id': product_id,
            'product_qty': product_qty,
            csrfmiddlewaretoken: token
        },
        success: function (response) {
            console.log(response);
            alertify.success(response.status);
            $this.find('.qty-input').val(response.new_qty);
        }
    });
});

//delete cart
   $('.delete-cart-item').click(function (e) {
        e.preventDefault();

        var product_id = $(this).data('product-id');
        var token = $('input[name=csrfmiddlewaretoken]').val();

        $.ajax({
            method: "POST",
            url: "/delete-cart-item/",
            data: {
                'product_id': product_id,
                csrfmiddlewaretoken: token
            },
            success: function (response) {
                alertify.success(response.status);
                location.reload();  // Refresh the page
            }
        });
    });

    //add to wishlist
        $('.addtowishlist').click(function (e) {
        e.preventDefault();
                // Extract values
        var product_id = $(this).closest('.product_data').find('.product_id').val();
        var token=$('input[name=csrfmiddlewaretoken]').val();

        $.ajax({
            method: "POST",
            url: "http://127.0.0.1:8000/add-to-wishlist/",
            data: {
                'product_id': product_id,
            csrfmiddlewaretoken: token
                },
        success: function (response) {
                console.log(response);
                console.log("Product ID:", product_id);
                alertify.success(response.status);
                },
        error: function (xhr, status, error) {
                console.log("Product ID:", product_id);
                console.error("Error:", error);
                alertify.error("Something went wrong while adding to cart.");
                }
            });
        });

        $('.delete-wishlist-item').click(function (e) {
    e.preventDefault();
    var product_id = $(this).data('product-id');
    var token = $('input[name=csrfmiddlewaretoken]').val();

    $.ajax({
        method: "POST",
        url: "/delete-wishlist-item/",
        data: {
            'product_id': product_id,
            csrfmiddlewaretoken: token
        },
        success: function (response) {
            alertify.success(response.status);
            location.reload();
        },
        error: function () {
            alertify.error("Error removing item from wishlist.");
        }
    });
});
});
