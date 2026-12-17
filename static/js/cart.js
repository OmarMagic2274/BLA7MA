
document.addEventListener("DOMContentLoaded", () => {
    const quantityInputs = document.querySelectorAll(
        'input[name="quantity"]'
    );

    quantityInputs.forEach(input => {
        input.addEventListener("change", () => {
            if (Number(input.value) < 1) {
                input.value = 1;
            }
        });
    });

    const forms = document.querySelectorAll(".food-card form");

    forms.forEach(form => {
        form.addEventListener("submit", event => {
            const button = form.querySelector("button");

            if (button) {
                button.textContent = "Adding...";
                button.disabled = true;
            }
        });
    });
});
