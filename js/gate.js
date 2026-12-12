/* Checkout buttons go straight to Stripe (Stripe collects the email).
   Any link with data-gate="Product name" still fires the Meta pixel
   InitiateCheckout event, then continues to checkout. */
(function(){
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[data-gate]');if(!a)return;
    try{if(window.fbq){fbq('track','InitiateCheckout',{content_name:a.getAttribute('data-gate')})}}catch(x){}
  },true);
})();
