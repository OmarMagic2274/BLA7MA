document.addEventListener("DOMContentLoaded", function () {

    const pricingType = document.getElementById("pricing_type");

    const singlePrice = document.getElementById("single_price");

    const sizePrices = document.getElementById("size_prices");

    const singleInput = singlePrice.querySelector("input");

    const sizeInputs = sizePrices.querySelectorAll("input");

    pricingType.addEventListener("change", function () {

        if (pricingType.value === "sizes") {

            singlePrice.hidden = true;
            sizePrices.hidden = false;

            singleInput.disabled = true;
            singleInput.required = false;

            sizeInputs.forEach(input => {
                input.disabled = false;
                input.required = true;
            });

        } else {

            singlePrice.hidden = false;
            sizePrices.hidden = true;

            singleInput.disabled = false;
            singleInput.required = true;

            sizeInputs.forEach(input => {
                input.disabled = true;
                input.required = false;
            });

        }

    });

});