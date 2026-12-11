/* Email step before Stripe checkout.
   Any link with data-gate="Product name" opens this step first.
   Consent ticked: the email goes to the Kit form "Checkout interest".
   Either way the buyer continues to Stripe with the email prefilled. */
(function(){
  var KIT='https://app.kit.com/forms/10319382/subscriptions';
  var css='.gt-bg{position:fixed;inset:0;background:rgba(15,15,14,.82);z-index:100;display:none;align-items:center;justify-content:center;padding:1rem}'+
  '.gt-bg.on{display:flex}.gt{background:#0F0F0E;color:#E8E4DA;border:1px solid rgba(201,168,76,.45);border-radius:8px;max-width:430px;width:100%;padding:1.6rem 1.4rem 1.3rem;position:relative;font-family:Inter,system-ui,sans-serif}'+
  '.gt h3{font-family:"Playfair Display",Georgia,serif;font-style:italic;color:#C9A84C;font-size:26px;line-height:1.15;margin:0 0 .35rem}'+
  '.gt .gp{font-size:15px;color:#E8E4DA;margin:0 0 1rem;line-height:1.5}.gt .gp b{color:#fff}'+
  '.gt label.f{display:block;font-size:13px;color:#CFCABE;margin:.7rem 0 .3rem}'+
  '.gt input[type=text],.gt input[type=email]{width:100%;padding:13px 12px;border-radius:5px;border:1px solid #4A4740;background:#1A1A18;color:#fff;font-size:16px}'+
  '.gt .gc{display:flex;gap:.6rem;align-items:flex-start;margin:1rem 0 .2rem;font-size:13.5px;color:#E8E4DA;line-height:1.45;cursor:pointer}.gt .gc input{margin-top:3px;width:18px;height:18px;flex:none;accent-color:#C9A84C}'+
  '.gt button.go{width:100%;margin-top:1.1rem;background:#C9A84C;color:#0F0F0E;border:0;border-radius:5px;padding:16px;font-weight:700;font-size:15px;letter-spacing:.05em;text-transform:uppercase;cursor:pointer}'+
  '.gt .gx{position:absolute;top:.6rem;right:.8rem;background:none;border:0;color:#CFCABE;font-size:26px;cursor:pointer;line-height:1}'+
  '.gt .gn{font-size:12.5px;color:#A8A49A;margin-top:.8rem;line-height:1.5;text-align:center}.gt .ge{color:#E4C97A;font-size:13.5px;margin-top:.5rem;display:none}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  var bg=document.createElement('div');bg.className='gt-bg';bg.innerHTML=
   '<form class="gt" novalidate><button type="button" class="gx" aria-label="Close">&times;</button>'+
   '<h3>Almost there</h3><p class="gp">Where should your setup details go? Next is a secure Stripe checkout for <b class="gn-p"></b>.</p>'+
   '<label class="f" for="gt-n">First name</label><input type="text" id="gt-n" autocomplete="given-name">'+
   '<label class="f" for="gt-e">Email</label><input type="email" id="gt-e" autocomplete="email" required>'+
   '<label class="gc"><input type="checkbox" id="gt-c"><span>Email me training tips and offers from Coach Sangster. Unsubscribe anytime.</span></label>'+
   '<p class="ge" id="gt-err">Enter a valid email.</p>'+
   '<button type="submit" class="go">Continue to checkout</button>'+
   '<p class="gn">Card, Apple Pay or Link. Your price plus tax is shown before you pay.</p></form>';
  document.body.appendChild(bg);
  var f=bg.querySelector('form'),href='',prod='';
  function close(){bg.classList.remove('on')}
  bg.querySelector('.gx').onclick=close;bg.addEventListener('click',function(e){if(e.target===bg)close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[data-gate]');if(!a)return;
    e.preventDefault();e.stopPropagation();href=a.href;prod=a.getAttribute('data-gate');
    bg.querySelector('.gn-p').textContent=prod;bg.classList.add('on');
    setTimeout(function(){document.getElementById('gt-e').focus()},50);
  },true);
  f.onsubmit=function(e){
    e.preventDefault();
    var em=document.getElementById('gt-e').value.trim(),nm=document.getElementById('gt-n').value.trim(),ok=document.getElementById('gt-c').checked;
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)){document.getElementById('gt-err').style.display='block';return}
    var btn=f.querySelector('.go');btn.disabled=true;btn.textContent='Opening checkout...';
    var go=function(){location.href=href+(href.indexOf('?')<0?'?':'&')+'prefilled_email='+encodeURIComponent(em)};
    try{if(window.fbq){fbq('track','Lead',{content_name:prod+' checkout'});fbq('track','InitiateCheckout',{content_name:prod})}}catch(x){}
    if(ok){
      var body=new URLSearchParams({email_address:em,first_name:nm});
      Promise.race([fetch(KIT,{method:'POST',mode:'no-cors',body:body}).catch(function(){}),new Promise(function(r){setTimeout(r,1500)})]).then(go);
    }else{go()}
  };
})();
