// razorpay.js
document.getElementById("paymentForm").onsubmit = function (e) {
    e.preventDefault();
    const amount = document.querySelector('input[name="amount"]').value;
  
    fetch('/buy/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie("csrftoken"),
      },
      body: JSON.stringify({
        username: 'Navneet', // Replace with actual form field values
        password: '123',
        confirm_password: '123',
        email: 'YOUR_EMAIL@gmial.com',
        phone_number: '8447365796',
        amount: amount,
        batch: 'SV11',
      }),
    })
      .then((response) => response.json())
      .then((data) => {
        const options = {
          key: 'rzp_test_bML585fbrOdWl0',
          amount: data.amount,
          currency: data.currency,
          order_id: data.order_id,
          name: 'Your Company Name',
          description: 'Payment for your service',
          image: 'https://your-company-logo.png',
          handler: function (response) {
            window.location.href=`http://127.0.0.1:8000/success/?razorpay_order_id=${response.razorpay_order_id}&razorpay_payment_id=${response.razorpay_payment_id}&razorpay_signature=${response.razorpay_signature}`
            // Handle the response after successful payment
            console.log(response);
            // Add further logic here, like showing a success message or redirecting the user to a success page.
          },
          prefill: {
            name: 'John Doe',
            email: 'john@example.com',
            contact: '+919999999999',
          },
        };
        const rzp = new Razorpay(options);
        rzp.open();
      });
  };
  
  // Function to get CSRF token from the cookies
  function getCookie(name) {
    var cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      var cookies = document.cookie.split(';');
      for (var i = 0; i < cookies.length; i++) {
        var cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === name + '=') {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }
  