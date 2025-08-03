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
});