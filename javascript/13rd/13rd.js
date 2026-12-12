// var check = document.getElementById("shippingInfo");
// check.addEventListener("click", function() {

//     if (check.checked ==true) {
//         document.getElementById("shippingName").value = document.getElementById("billingName").value;

//     }
//     else {
//         document.getElementById("shippingName").value = "";
//     }
// });


// var check = document.getElementById("shippingInfo");

// check.addEventListener("click", function() {

//     if (check.checked == true) {
//         document.getElementById("shippingName").value =
//             document.getElementById("billingName").value;
//     }
//     else {
//         document.getElementById("shippingName").value = "";
//     }

// });


var check = document.getElementById("shippingInfo");

check.addEventListener("click", function() {

    if (check.checked == true) {
        document.getElementById("shippingName").value =
            document.getElementById("billingName").value;

        document.getElementById("shippingPhone").value =
            document.getElementById("billingPhone").value;

        document.getElementById("shippingAddress").value =
            document.getElementById("billingAddress").value;
    }
    else {
        document.getElementById("shippingName").value = "";
        document.getElementById("shippingPhone").value = "";
        document.getElementById("shippingAddress").value = "";
    }

});
