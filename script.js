// ==========================
// CART
// ==========================

let cartCount = 0;

const cartCountElement =
document.getElementById("cart-count");

// ==========================
// ADD TO CART
// ==========================

const buttons =
document.querySelectorAll(".add-to-cart");

buttons.forEach(button => {

    button.addEventListener("click", () => {

        cartCount++;

        cartCountElement.innerText = cartCount;

    });

});