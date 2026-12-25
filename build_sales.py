import os, html
HEAD_TRACK = open('playbook/index.html').read().split('<meta charset')[0].split('<head>')[1]
PIXEL = """<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','1690944922623656');fbq('track','PageView');fbq('track','ViewContent',{content_name:'%s',value:%d,currency:'CAD'});
document.addEventListener('click',function(e){var a=e.target.closest('a[href*="buy.stripe.com"]');if(!a||!window.fbq)return;fbq('track','InitiateCheckout',{content_name:'%s',value:%d,currency:'CAD'});});
</script>"""

P = {
 "size-playbook": dict(
  name="The Size Playbook", price=39, link="https://buy.stripe.com/fZu7sKfHF0iZgqT8gI48004",
  title="The Size Playbook | 14 Weeks to More Muscle | Coach Sangster",
  desc="14 weeks built for one goal: more muscle. 4 or 6 days a week in a commercial gym. $39 + tax, one payment.",
  hero="/img/size_hero.jpg", img2="/img/size_squat.jpg", img3="/img/size_bench.jpg",
  kick="The Size Playbook",
  h1="Training hard and still not getting bigger?", h1b="It's the plan, not you",
  sub="14 weeks built for one goal: more muscle. Every session is planned for you, from warm-up to cooldown.",
  why_h="Why the mirror stopped changing",
  why=["Random workouts don't add up. Muscle comes from doing the right work, then a little more of it, week after week.",
       "The Size Playbook does that for you. Sets build through each phase, effort climbs on purpose, and the exercises change at week 8 so you keep growing."],
  get=["14 weeks, planned session by session","Train 4 or 6 days a week, your choice","Built for a commercial gym: barbells, dumbbells, cables and machines",
       "Exercise demo videos in the app","You pick your weights, guided by how hard each set should feel","Warm-ups with extra options for a tight low back or cranky shoulders",
       "A Read Me First guide and a Fuel Guide with your daily calories and protein"],
  weeks=[("Week 1","Intro","Learn the moves and find your weights."),("Weeks 2 to 7","Phase 1","Sets and effort build week to week."),
         ("Week 8","Transition","New exercises and a lighter week to recover."),("Weeks 9 to 14","Phase 2","Build again with the new exercises.")],
  forwho=["You train, but you've stopped seeing changes","You want a plan to follow, not more workouts to piece together","You have a gym membership and can train 4 or 6 days a week"],
  faq=[("Do I need to know my maxes?","No. You pick your weights by how hard each set should feel. Week 1 teaches you how, and the Read Me First guide explains it."),
       ("4 days or 6 days?","You choose at checkout. 4 days is Upper, Lower, rest, Upper, Lower. 6 days is Push, Pull, Legs, twice."),
       ("What equipment do I need?","A commercial gym. Barbells, dumbbells, cables and the usual machines."),
       ("How do I get the program?","Pay, then join the Relay app with the link in your email. Your program shows up within the hour."),
       ("Is it a subscription?","No. One payment of $39 + tax and the 14 weeks are yours. It's a final sale.")],
  ),
 "homegrown": dict(
  name="Homegrown", price=29, link="https://buy.stripe.com/8x28wOanl0iZ1vZ2Wo48005",
  title="Homegrown | 14 Weeks of Home Training | Coach Sangster",
  desc="Build real strength and muscle at home with dumbbells and a bench. 14 weeks, 3 days a week. $29 + tax, one payment.",
  hero="/img/home_hero.jpg", img2="/img/home_row.jpg", img3="/img/home_lunge.jpg",
  kick="Homegrown",
  h1="No time for the gym?", h1b="Build real muscle at home",
  sub="14 weeks of full body training, 3 days a week. All you need is dumbbells and a bench.",
  why_h="Why home workouts usually stall",
  why=["Most home training is whatever you can think of that day. Same weights, same moves, no plan, so nothing changes.",
       "Homegrown gives you a real program. Effort builds through each phase, the exercises change at week 8, and when your heaviest dumbbells get easy, the plan shows you how to keep progressing."],
  get=["14 weeks, planned session by session","3 full body days a week","All you need: dumbbells up to 50 lb and a bench that inclines",
       "Exercise demo videos in the app","You pick your weights, guided by how hard each set should feel","Warm-ups with extra options for a tight low back or cranky shoulders",
       "A Read Me First guide and a Fuel Guide with your daily calories and protein"],
  weeks=[("Week 1","Intro","Learn the moves and find your weights."),("Weeks 2 to 7","Phase 1","Effort builds week to week."),
         ("Week 8","Transition","New exercises and a lighter week to recover."),("Weeks 9 to 14","Phase 2","Build again with the new exercises.")],
  forwho=["You train at home or want to start","You have dumbbells and a bench, or you're ready to get them","You want a plan you can follow 3 days a week"],
  faq=[("What if my dumbbells only go to 50 lb?","That's what it's built for. When the heaviest weight gets easy, you slow the lowering and add a pause, so the work keeps getting harder."),
       ("Do I need to know my maxes?","No. You pick your weights by how hard each set should feel. Week 1 teaches you how."),
       ("Do I need a gym?","No. Dumbbells up to 50 lb and a bench that inclines. A wall, a doorway and a step cover a few warm-up and calf moves."),
       ("How do I get the program?","Pay, then join the Relay app with the link in your email. Your program shows up within the hour."),
       ("Is it a subscription?","No. One payment of $29 + tax and the 14 weeks are yours. It's a final sale.")],
  ),

 "strength-block": dict(
  name="The Strength Block", price=39, link="https://buy.stripe.com/14A9AS2UTaXDdeHcwY48006",
  title="The Strength Block | 14-Week Strength Program | Coach Sangster",
  desc="14 weeks built to get you stronger on squat, bench and deadlift. 4 or 6 days a week in a commercial gym. $39 + tax, one payment.",
  hero="/img/strength_hero.jpg", img2="/img/strength_squat.jpg", img3="/img/strength_bench.jpg",
  kick="The Strength Block",
  h1="Lifting the same weights every month?", h1b="Get a plan that moves them",
  sub="14 weeks built to get you stronger on squat, bench and deadlift. Every session is planned for you, from warm-up to cooldown.",
  why_h="Why your numbers stopped moving",
  why=["Strength comes from the right weight on the bar, week after week. Guess the weight and you either spin your wheels or grind yourself down.",
       "The Strength Block starts by finding your numbers. From week 2 your squat, bench and deadlift weights come from those numbers, and they climb as you get stronger."],
  get=["14 weeks, planned session by session","Train 4 or 6 days a week, your choice","Built for a commercial gym: barbells, dumbbells, cables and machines",
       "Squat, bench and deadlift weights set from your own numbers","Everything else guided by how hard each set should feel",
       "Exercise demo videos in the app","Warm-ups with extra options for a tight low back or cranky shoulders",
       "A Read Me First guide and a Fuel Guide with your daily calories and protein"],
  weeks=[("Week 1","Find your numbers","Test your squat, bench and deadlift."),("Weeks 2 to 7","Phase 1","Your main lifts build week to week."),
         ("Week 8","Transition","New exercises and a lighter week to recover."),("Weeks 9 to 14","Phase 2","Build again, heavier, with the new exercises.")],
  forwho=["You train, but your lifts have stalled","You want your weights planned, not guessed","You have a gym membership and can train 4 or 6 days a week"],
  faq=[("Do I need to know my maxes?","No. Week 1 finds your numbers for you, and the Read Me First guide shows you how to set them in the app."),
       ("Which weights are set for me?","Squat, bench and deadlift, from your week 1 numbers. Every other exercise you pick by how hard each set should feel."),
       ("4 days or 6 days?","You choose at checkout. 4 days is Upper, Lower, rest, Upper, Lower. 6 days is Push, Pull, Legs, twice."),
       ("What equipment do I need?","A commercial gym. Barbells, dumbbells, cables and the usual machines."),
       ("How do I get the program?","Pay, then join the Relay app with the link in your email. Your program shows up within the hour."),
       ("Is it a subscription?","No. One payment of $39 + tax and the 14 weeks are yours. It's a final sale.")],
  ),
 "home-strong": dict(
  name="Home Strong", price=29, link="https://buy.stripe.com/dRmbJ0dzx9TzgqTdB248007",
  title="Home Strong | 14 Weeks of Home Strength Training | Coach Sangster",
  desc="Get stronger at home with dumbbells and a bench. 14 weeks, 3 days a week. $29 + tax, one payment.",
  hero="/img/homestrong_hero.jpg", img2="/img/homestrong_row.jpg", img3="/img/homestrong_lunge.jpg",
  kick="Home Strong",
  h1="Training at home and not getting stronger?", h1b="Give it a real plan",
  sub="14 weeks of strength training, 3 days a week. All you need is dumbbells and a bench.",
  why_h="Why home training stalls",
  why=["Most home workouts are a random mix of whatever you feel like that day. No plan, no build, so nothing changes.",
       "Home Strong is built around one main lift a day: squat, press or hinge. Your main lifts move from sets of 8, to 6, to 5 as you get stronger, and when your heaviest dumbbells get easy, the plan shows you how to keep progressing."],
  get=["14 weeks, planned session by session","3 full body days a week","All you need: dumbbells and a bench that inclines",
       "Exercise demo videos in the app","You pick your weights, guided by how hard each set should feel",
       "A different warm-up each day to match the main lift",
       "A Read Me First guide and a Fuel Guide with your daily calories and protein"],
  weeks=[("Week 1","Intro","Learn the moves and find your weights."),("Weeks 2 to 7","Phase 1","Main lifts move from sets of 8, to 6, to 5."),
         ("Week 8","Transition","New exercises and a lighter week to recover."),("Weeks 9 to 14","Phase 2","Build again with the new exercises.")],
  forwho=["You train at home or want to start","You want to get stronger, not just sweat","You have dumbbells and a bench, or you're ready to get them"],
  faq=[("What if my dumbbells aren't that heavy?","When your heaviest weight gets easy, you slow the lowering and add a pause, so the same dumbbell keeps getting harder."),
       ("Do I need to know my maxes?","No. You pick your weights by how hard each set should feel. Week 1 teaches you how."),
       ("Do I need a gym?","No. Dumbbells and a bench that inclines."),
       ("How is this different from Homegrown?","Homegrown is built for muscle. Home Strong is built for strength, with heavier main lifts and lower reps as the weeks go on."),
       ("How do I get the program?","Pay, then join the Relay app with the link in your email. Your program shows up within the hour."),
       ("Is it a subscription?","No. One payment of $29 + tax and the 14 weeks are yours. It's a final sale.")],
  ),
}

CSS = """*{box-sizing:border-box;margin:0;padding:0}
:root{--black:#0F0F0E;--off:#1A1A18;--gold:#C9A84C;--goldlt:#E4C97A;--white:#F6F4EF;--muted:#6E6E66;--body:#2E2E2A;--line:#E2DDD4;--fd:'Playfair Display',Georgia,serif;--fb:'Inter',system-ui,sans-serif}
html{scroll-behavior:smooth}body{font-family:var(--fb);background:var(--white);color:var(--body);line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}
.top{position:sticky;top:0;z-index:50;background:var(--black);border-bottom:1px solid rgba(201,168,76,.2)}
.top a.bar{display:flex;justify-content:space-between;align-items:center;padding:.85rem 1.25rem;text-decoration:none;max-width:1100px;margin:0 auto;gap:.75rem}
.logo{font-family:var(--fd);font-weight:700;color:var(--white);font-size:17px;white-space:nowrap}.logo span{color:var(--gold)}
.tbtn{background:var(--gold);color:var(--black);font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:9px 14px;border-radius:3px;white-space:nowrap}
.hero{position:relative;color:#fff;background:var(--black)}
.hero .ph{position:relative;height:56vh;min-height:340px;background-size:cover;background-position:50% 45%;filter:brightness(.85)}
.hero .fade{position:absolute;left:0;right:0;top:calc(56vh - 120px);height:120px;background:linear-gradient(0deg,var(--black),rgba(15,15,14,0))}
.hero .in{position:relative;padding:1.25rem 1.25rem 2.5rem;max-width:720px;margin:0 auto;width:100%}
@media(min-width:900px){.hero{display:flex;min-height:80vh}.hero .ph{width:48%;height:auto;min-height:80vh}.hero .fade{display:none}.hero .in{align-self:center;padding:3rem}}
.kick{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);font-weight:700}
h1{font-size:clamp(32px,7vw,54px);line-height:1.08;font-weight:700;margin:.5rem 0 .25rem;letter-spacing:-.5px}
h1 em{display:block;font-family:var(--fd);font-style:italic;color:var(--gold)}
.sub{font-size:17px;color:#E8E4DA;margin:.9rem 0 1.4rem;max-width:560px}
.price{font-family:var(--fd);font-size:40px;font-weight:700;line-height:1}.price sup{font-size:18px;color:var(--gold)}
.pnote{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#CFCABE;margin:.35rem 0 1.1rem}
.cta{position:relative;display:inline-block;background:var(--gold);color:var(--black);font-weight:700;font-size:15px;letter-spacing:.05em;text-transform:uppercase;padding:16px 30px;border-radius:4px;text-decoration:none}
.cta::before{content:"";position:absolute;inset:-14px -16px}
.cta:hover{background:var(--goldlt)}
.small{font-size:13px;color:#CFCABE;margin-top:.7rem}
section{padding:3.25rem 1.25rem}.w{max-width:720px;margin:0 auto}
.eyebrow{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#9A7B2E;font-weight:700}
h2{font-size:clamp(24px,4.5vw,34px);line-height:1.15;color:var(--black);margin:.4rem 0 1rem;letter-spacing:-.3px}
h2 em{font-family:var(--fd);font-style:italic;color:#9A7B2E}
p{font-size:16.5px}p+p{margin-top:.8rem}
.list{list-style:none;margin-top:.5rem}.list li{padding:.7rem 0 .7rem 2rem;border-bottom:1px solid var(--line);position:relative;font-size:16px}
.list li::before{content:"";position:absolute;left:4px;top:1.05rem;width:12px;height:7px;border-left:2.5px solid var(--gold);border-bottom:2.5px solid var(--gold);transform:rotate(-45deg)}
.pics{display:grid;grid-template-columns:1fr 1fr;gap:.75rem;margin-top:1.5rem}.pics img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:6px;display:block}
.dark{background:var(--black);color:#E8E4DA}.dark h2{color:#fff}.dark h2 em{color:var(--gold)}.dark .eyebrow{color:var(--gold)}
.weeks{margin-top:.5rem}.wk{display:flex;gap:1rem;padding:.9rem 0;border-bottom:1px solid rgba(201,168,76,.2)}
.wk b{min-width:118px;color:var(--gold);font-size:15px}.wk span{font-size:15.5px}.wk span strong{color:#fff}
.steps{counter-reset:s;list-style:none;margin-top:.5rem}.steps li{counter-increment:s;padding:.8rem 0 .8rem 2.6rem;position:relative;font-size:16px}
.steps li::before{content:counter(s);position:absolute;left:0;top:.75rem;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--gold);color:var(--black);font-weight:700;display:flex;align-items:center;justify-content:center;font-size:14px}
.coach{display:flex;gap:1.25rem;align-items:center;margin-top:.5rem}.coach img{width:110px;height:138px;object-fit:cover;border-radius:6px;flex:none}
.faq details{border-bottom:1px solid var(--line);padding:1rem 0}.faq summary{font-weight:600;cursor:pointer;font-size:16.5px;color:var(--black)}.faq details p{margin-top:.5rem;font-size:15.5px;color:var(--body)}
.final{text-align:center}.final .price{color:#fff}
.fine{font-size:12.5px;color:#8E8A80;margin-top:1.25rem}
.foot{padding:1.5rem 1.25rem 6rem;text-align:center;font-size:13px;color:var(--muted)}.foot a{color:#9A7B2E}
.sticky{position:fixed;left:0;right:0;bottom:0;z-index:40;background:var(--black);border-top:1px solid rgba(201,168,76,.3);padding:.7rem 1rem;display:flex;justify-content:space-between;align-items:center;gap:.75rem;transform:translateY(110%);transition:transform .25s}
.sticky.on{transform:none}.sticky div{color:#fff;font-size:14px;line-height:1.3}.sticky div small{display:block;color:#CFCABE;font-size:12px}
.sticky a{position:relative;background:var(--gold);color:var(--black);font-weight:700;font-size:13px;text-transform:uppercase;letter-spacing:.05em;padding:12px 18px;border-radius:4px;text-decoration:none;white-space:nowrap}
.sticky a::before{content:"";position:absolute;inset:-12px -14px}
"""

def esc(s): return html.escape(s, quote=False)

def build(slug, d):
    n, pr, L = d['name'], d['price'], d['link']
    li = lambda xs: "".join(f"<li>{esc(x)}</li>" for x in xs)
    weeks = "".join(f'<div class="wk"><b>{a}</b><span><strong>{b}.</strong> {esc(c)}</span></div>' for a, b, c in d['weeks'])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in d['faq'])
    why = "".join(f"<p>{esc(x)}</p>" for x in d['why'])
    return f"""<!DOCTYPE html>
<html lang="en"><head>{HEAD_TRACK}<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{d['title']}</title><meta name="description" content="{d['desc']}"><link rel="canonical" href="https://coachsangster.com/{slug}/">
<meta property="og:title" content="{n} | Coach Sangster"><meta property="og:description" content="{d['desc']}"><meta property="og:image" content="https://coachsangster.com{d['hero']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,700;1,700&display=swap" rel="stylesheet">
<style>{CSS}</style>{PIXEL % (n, pr, n, pr)}</head><body>
<nav class="top"><a class="bar" href="{L}"><span class="logo">{esc(n).replace(' ', ' <span>', 1) + '</span>' if ' ' in n else esc(n)}</span><span class="tbtn">Get it · ${pr} + tax</span></a></nav>
<header class="hero"><div class="ph" style="background-image:url('{d['hero']}')"></div><div class="fade"></div><div class="in">
<div class="kick">{esc(d['kick'])} · 14-week plan</div><h1>{esc(d['h1'])}<em>{esc(d['h1b'])}</em></h1><p class="sub">{esc(d['sub'])}</p>
<div class="price"><sup>$</sup>{pr}</div><div class="pnote">CAD + tax · one payment · no subscription</div>
<a class="cta" id="hero-cta" href="{L}">Get {esc(n)}</a><p class="small">Pay now, then set up your app in 2 minutes.</p></div></header>

<section><div class="w"><span class="eyebrow">The problem</span><h2>{esc(d['why_h'])}</h2>{why}</div></section>

<section style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><div class="w"><span class="eyebrow">What you get</span><h2>Everything is <em>planned for you</em></h2><ul class="list">{li(d['get'])}</ul>
<div class="pics"><img src="{d['img2']}" alt="Coach Sangster training" loading="lazy"><img src="{d['img3']}" alt="Coach Sangster training" loading="lazy"></div></div></section>

<section class="dark"><div class="w"><span class="eyebrow">Your 14 weeks</span><h2>A plan that <em>builds</em></h2><div class="weeks">{weeks}</div></div></section>

<section><div class="w"><span class="eyebrow">How it works</span><h2>Start training <em>today</em></h2><ol class="steps">
<li>Pay securely through Stripe.</li><li>Check your email and join the Relay app with your link. Use the same name you used at checkout.</li><li>Your program shows up in the app within the hour. Open today's session and go.</li></ol>
<h2 style="margin-top:2rem">This is <em>for you</em> if</h2><ul class="list">{li(d['forwho'])}</ul></div></section>

<section style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><div class="w"><span class="eyebrow">Your coach</span><h2>Written by a coach <em>who still trains</em></h2>
<div class="coach"><img src="/coach_bio.jpg" alt="Coach Sangster" loading="lazy"><p>I'm William Sangster. 19 years training in the gym, 5 years coaching. Certified through ISSA, Mike Robertson's Complete Coach and Sebastian Oreb's SSIC. Every session in this plan is one I'd run myself.</p></div></div></section>

<section class="faq"><div class="w"><span class="eyebrow">Questions</span><h2>Quick <em>answers</em></h2>{faq}</div></section>

<section class="dark final"><div class="w"><h2>Ready for <em>14 weeks</em> that add up?</h2><div class="price"><sup>$</sup>{pr}</div><div class="pnote">CAD + tax · one payment</div>
<a class="cta" href="{L}">Get {esc(n)}</a><p class="small">Pay now, then set up your app in 2 minutes.</p>
<p class="fine">Final sale. General training guidance for healthy adults, not medical advice. Check with your doctor before starting a new program.</p></div></section>
<div class="foot">Want a coach in your corner? <a href="/#apply">Apply for online 1:1</a><br>Not ready for that? <a href="/playbook/">See The Playbook</a></div>
<div class="sticky" id="sticky"><div>{esc(n)}<small>${pr} + tax · one payment</small></div><a href="{L}">Get it</a></div>
<script>(function(){{var h=document.getElementById('hero-cta'),s=document.getElementById('sticky');function f(){{var r=h.getBoundingClientRect();s.classList.toggle('on',r.bottom<0)}}addEventListener('scroll',f,{{passive:true}});f()}})();</script>
</body></html>"""

for slug, d in P.items():
    os.makedirs(slug, exist_ok=True)
    open(f"{slug}/index.html", "w").write(build(slug, d))
    print("built", slug)
