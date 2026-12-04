import html, os, re, shutil, json
import content as C
TABS=[("home","🏠","Home"),("wed","💍","Weddings"),("corp","💼","Corporate"),("ny","🎆","New Year"),("stay","🏨","Stay"),("google","🔍","Google"),("proven","⭐","Past")]
def nextbtn(sid):
    ids=[t[0] for t in TABS]; i=ids.index(sid)
    if i+1>=len(ids): return ""
    n=TABS[i+1]; return f'<a class="next" href="#{n[0]}">Next: {n[1]} {n[2]} →</a>'
tabbar='<nav class="tabs">'+"".join(f'<a href="#{t[0]}"><span>{t[1]}</span>{t[2]}</a>' for t in TABS)+'</nav>'
e = lambda t: html.escape(t).replace("\n", "<br>")

def text_block(p):
    vis, rest = p[:125], p[125:]
    if not rest: return f'<div class="pt">{e(p)}</div>'
    return f'<div class="pt">{e(vis)}<span class="rest">{e(rest)}</span><button class="more" type="button" onclick="this.parentNode.classList.add(\'open\')">… See more</button></div>'

HEAD = '<div class="fb-h"><div class="av"><img src="assets/logo.jpg" alt=""></div><div><b>Simcha Island by Crafted Celebration</b><small>Sponsored · 🌐</small></div><span class="dots">···</span></div>'
def cta_bar(h, d, c): return f'<div class="cta"><div><small>FORM ON FACEBOOK</small><b>{e(h)}</b><small>{e(d)}</small></div><span class="btn">{e(c)}</span></div>'

def ad_html(a, camp):
    k = a["id"]
    L = "ABC"[camp["ads"].index(a)]
    kind = "🎬 Video ad" if "video" in a else ("🎠 Carousel ad" if "cards" in a else "🖼️ Picture ad")
    o = [f'<article class="ad" id="ad-{k}"><div class="opt"><span class="ol">Option {L}</span><div><b>{kind}</b><small>{e(a["fmt"])} · Ad {k}</small></div></div><div class="fb">{HEAD}{text_block(a["primary"])}']
    if "cards" in a:
        cards = "".join(f'<div class="card"><img loading="lazy" src="{c[0]}" alt=""><div class="cbar"><div><b>{e(c[1])}</b><small>{e(c[2])}</small></div><span class="btn sm">{e(a["cta"])}</span></div></div>' for c in a["cards"])
        dots = "".join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(len(a["cards"])))
        o.append(f'<div class="car"><button class="arr l" type="button" aria-label="Previous">‹</button><div class="track">{cards}</div><button class="arr r" type="button" aria-label="Next">›</button><div class="cdots">{dots}</div></div>')
    elif "video" in a:
        o.append(f'<div class="vid"><video src="assets/{a["video"]}.mp4" poster="assets/{a["video"]}_poster.jpg" controls playsinline muted loop preload="metadata"></video><span class="vtag">▶ Tap to play</span></div>' + cta_bar(a["head"], a["desc"], a["cta"]))
    else:
        o.append(f'<div class="img"><img src="{a["media"]}" alt=""></div>' + cta_bar(a["head"], a["desc"], a["cta"]))
    o.append('<div class="react"><span>👍 Like</span><span>💬 Comment</span><span>↗ Share</span></div></div>')
    rows = [("Creative", e(a["src"]))]
    if a.get("head"): rows += [(f'Headline <em>{len(a["head"])}/40</em>', e(a["head"])), ("Description", e(a["desc"]))]
    rows.append(("Button", e(a["cta"])))
    if "cards" in a: rows.append(("Cards", "<ol>" + "".join(f"<li><b>{e(c[1])}</b> · {e(c[2])}</li>" for c in a["cards"]) + "</ol>"))
    rows.append((f'Primary text <em>{len(a["primary"])} chars</em>', e(a["primary"])))
    o.append('<details class="spec"><summary>Ad details: text, headline, button</summary><table>' + "".join(f"<tr><th>{x}</th><td>{y}</td></tr>" for x, y in rows) + '</table></details>' + feedback(k, f'{camp["title"]} · Option {L} ({kind[2:].strip()})', camp["id"]) + '</article>')
    return "".join(o)

def form_html(f):
    intro, qs = f
    return ('<details class="spec form-d"><summary>Instant Form the customer fills</summary><div class="form"><p>' + e(intro) + '</p><ol>' +
            "".join(f"<li><b>{e(q)}</b><small>{e(o)}</small></li>" for q, o in qs) +
            '<li><b>Name · Phone (prefilled) · City</b></li></ol><p class="mut">Thank-you screen: “Our team will call you within 15 minutes with dates and the full cost sheet.”</p></div></details>')

QS = {
 "wed": [("Landing page", "Google ads and the website button will open <b>weddings.craftedcelebration.in</b>. Is that the right page?"),("GST", "Are the wedding prices <b>₹9 Lakh</b> and <b>₹18 Lakh</b> including GST, or + GST?"),
         ("Offer dates", "Your wedding posters say <b>“New Year offer · selected dates”</b>: ₹9 L (was ₹11 L) and ₹18 L (was ₹21 L). On which wedding dates does this lower price apply, and till when is the offer open?"),
         ("Rooms", "Some posters say <b>125+ rooms</b>, the website says <b>116</b>. Which number should the ads use?"),
         ("Phone", "The ₹9 L and ₹18 L posters show <b>78980 88803 / 92015 94249</b>. Should wedding ads show <b>70202 45100 / 92015 94241</b> instead?")],
 "corp": [("Landing page", "Google ads and the website button will open <b>corporate.craftedcelebration.in</b>. Is that the right page?"),("Day outing price", "The new poster says <b>₹999 / ₹1,499 / ₹1,699</b> per person, but the corporate page shows <b>₹1,699 / ₹2,499 / ₹3,499</b>. Which is correct? We will update the page to match."),
          ("GST", "Is the offsite price <b>₹4,750</b> per person per night including GST, or + GST?"),
          ("Phone", "Should corporate ads show <b>70202 45100 / 92015 94241</b>?")],
 "ny": [("Landing page", "Google ads and the website button will open <b>staycation.craftedcelebration.in (we add a New Year section)</b>. Is that the right page?"),("GST", "Is <b>₹8,500 per couple</b> including GST, or + GST?"),
        ("Early bird", "The poster says <b>early-bird price</b>. Till which date is ₹8,500 valid, and what is the price after that?"),
        ("Phone", "Should New Year ads show <b>88899 10811 / 88899 10812</b>?")],
 "stay": [("Landing page", "Google ads and the website button will open <b>staycation.craftedcelebration.in (we update the price)</b>. Is that the right page?"),("Price", "One creative says <b>₹4,999</b> (extra person ₹999), another says <b>₹5,999</b> (extra person ₹1,299), and the staycation page says <b>₹6,500–₹8,000</b> a night. Which price should the ads show for December and January? We will update the page to match."),
          ("Days", "Is the price valid every day, or weekdays only? Any blackout dates (Christmas, New Year)?"),
          ("Phone", "Should staycation ads show <b>88899 10811 / 88899 10812</b>?")],
}

ANS = {
 "wed": dict(when="4 Dec, 11:25 am", ans=[("Landing page","Yes, weddings.craftedcelebration.in"),("GST","Prices are + GST"),("Offer dates","Offer open on all dates"),("Rooms","100+ rooms"),("Phone","Show 70202 45100 / 92015 94241")],
             note="The posters and details are from the previous agency and have run for 6+ months. New, engaging creatives need to be designed first.",
             done="Ad text now says ₹9 L / ₹18 L + GST, valid on all dates, 100+ rooms. Posters and reel are being redesigned."),
 "corp": dict(when="4 Dec, 11:27 am", ans=[("Landing page","OK, corporate.craftedcelebration.in"),("Day outing price","₹999 / ₹1,499 / ₹1,699"),("GST","Prices exclude GST"),("Phone","Yes, 70202 45100 / 92015 94241")],
             note="Recreate the content and design. The data and information shared are for reference.",
             done="Ad text now says ₹999 + GST and offsites ₹4,750 + GST. The corporate page will be updated to ₹999 / ₹1,499 / ₹1,699. New creatives are being designed."),
 "ny": dict(when="4 Dec, 11:28 am · ✅ Approved", ans=[("Landing page","Yes, staycation.craftedcelebration.in"),("GST","Included"),("Early bird","₹8,500 valid till 15 Dec, then ₹10,999"),("Phone","OK, 88899 10811 / 88899 10812")],
             note="Recreate the poster.",
             done="Ad text now says ₹8,500 incl. GST till 15 Dec, then ₹10,999. A new poster is being designed."),
}

def status(sid):
    if sid not in ANS: return '<div class="stat wait">⏳ Waiting for Mr. Abhishek’s answers on this campaign (Option A box below).</div>'
    return f'<div class="stat ok">✅ Answered on {e(ANS[sid]["when"])}. 🎨 New creatives in progress: {e(ANS[sid]["note"])}</div>'

def feedback(cid, title, sid=None, short=False):
    qs = QS.get(sid, []) if (sid and str(cid).endswith("A")) else []
    qh = ""
    if qs and sid in ANS:
        a = ANS[sid]
        qh = (f'<div class="qs done"><h5>✅ Answered by Mr. Abhishek · {e(a["when"])}</h5><ul>' + "".join(f"<li><b>{e(t)}:</b> {e(v)}</li>" for t, v in a["ans"]) +
              f'</ul><p><b>His note:</b> “{e(a["note"])}”</p><p class="upd"><b>What we changed:</b> {e(a["done"])}</p></div>')
    elif qs:
        qh = '<div class="qs"><h5>⚠️ Please confirm before we launch</h5>' + "".join(
            f'<label class="q"><span><b>{i+1}. {e(t)}:</b> {q}</span><input name="q{i}" data-q="{e(t)}" placeholder="Your answer"></label>'
            for i, (t, q) in enumerate(qs)) + '</div>'
    return f'''<form class="fbk" data-camp="{cid}" data-title="{e(title)}" onsubmit="return sendFb(event,this)">
<h4>Mr. Abhishek's comments · {e(title)}</h4>{qh}
<div class="chips"><label><input type="radio" name="d" value="Approved"><span>✅ Approve</span></label><label><input type="radio" name="d" value="Changes needed"><span>✏️ Changes</span></label><label><input type="radio" name="d" value="Not approved"><span>❌ Reject</span></label></div>
<input name="n" placeholder="Your name" value="Abhishek Goyal" autocomplete="name">
<textarea name="c" rows="4" placeholder="Your comments on this option: price, photo, text, video…"></textarea>
<button type="submit">Submit comments</button><p class="ok" hidden></p></form>'''

secs = []
for k in C.CAMPAIGNS:
    secs.append(f'''<section id="{k["id"]}" class="camp"><div class="ch"><span class="code">{k["code"]}</span><h2>{e(k["title"])}</h2>
<div class="price">{e(k["price"])}</div>
<dl><dt>Budget</dt><dd>{e(k["budget"])}</dd><dt>Audience</dt><dd>{e(k["aud"])}</dd><dt>Lead goes to</dt><dd>{e(k["lead"])}</dd><dt>Call number</dt><dd>{e(k["phone"])}</dd><dt>Landing page</dt><dd>{e(k["lp"])}</dd></dl>
<p class="why">{e(k["why"])}</p>{form_html(k["form"])}</div>
{status(k["id"])}<div class="opts"><b>I have created 3 different options for this campaign</b><div class="ochips">{"".join(f'<a href="#ad-{a["id"]}"><span>{"ABC"[i]}</span>{"Video" if "video" in a else ("Carousel" if "cards" in a else "Picture")}</a>' for i, a in enumerate(k["ads"]))}</div><small>Scroll down to see each one. Under every option there is a box to approve it or comment. You can approve one, or all three so we test which brings cheaper leads.</small></div>
{''.join(ad_html(a, k) for a in k["ads"])}{nextbtn(k["id"])}</section>''')

gs = []
for g in C.GOOGLE:
    ph = "".join(f"<li>{e(h)} <em>{len(h)}/30</em></li>" for h in g["heads"])
    ds = "".join(f"<li>{e(d)} <em>{len(d)}/90</em></li>" for d in g["descs"])
    pr = "".join(f'<div><b>{e(p[1])}</b><span>{e(p[0])}</span><small>{e(p[2])}</small></div>' for p in g["prices"])
    gs.append(f'''<div class="gblock"><div class="opt"><span class="ol">{g["code"]}</span><div><b>🔍 Google search ad</b><small>{e(g["name"])} · {e(g["budget"])}</small></div></div>
<div class="serp"><small class="sp">Sponsored</small><div class="su"><span class="fav">S</span><div><b>Simcha Island</b><small>{e(g["lp"])}</small></div></div>
<span class="st">{e(g["heads"][1])} | {e(g["heads"][2])} | {e(g["heads"][0])}</span><p class="sd">{e(g["descs"][0])} {e(g["descs"][1])}</p>
<div class="gp">{pr}</div><div class="gc">📞 Call {g["call"]}</div></div>
<p class="why"><b>Last 6 months:</b> {e(g["past"])}</p>
<details class="spec"><summary>All 15 headlines, 4 descriptions, keywords</summary><b>Headlines</b><ol>{ph}</ol><b>Descriptions</b><ol>{ds}</ol><p><b>Keywords:</b> {e(g["kws"])}</p><p><b>Landing page:</b> {e(g["lp"])}</p></details>{feedback(g["code"], g["code"] + " · " + g["name"])}</div>''')
google = f'''<section id="google" class="camp"><div class="ch"><span class="code">G1 · G2 · G3 · Google Search</span><h2>Google Search ads</h2>
<div class="price">Weddings ₹9 L · Corporate ₹999 · Staycation ₹4,999 · New Year ₹8,500</div>
<dl><dt>Budget</dt><dd>₹400/day (Weddings 100 · Corporate 100 · Staycation + New Year 200)</dd><dt>Where</dt><dd>Search only. "Indore" keywords all India; generic keywords within 100 km</dd><dt>Goal</dt><dd>Calls first, then the enquiry form. Price assets show the price before the click</dd></dl>
<p class="why">These are the same Google campaigns that worked in the last 6 months, rewritten with the new prices. Before, none of the ads showed a price except “Stays from 6499/- for Couple”.</p></div>
<div class="opts"><b>3 Google search campaigns</b><small>Each one has its own comment box below it.</small></div>{''.join(gs)}{nextbtn("google")}</section>'''

pm = "".join(f"<tr><td>{e(a)}</td><td>{e(c)}</td><td>{e(d)}</td><td>{e(f)}</td></tr>" for a, b, c, d, ee, f in [(x[0], x[1], x[2], x[3], x[4], x[5]) for x in C.PROVEN_META] for _ in [0]) if False else \
     "".join(f"<tr><td>{e(x[0])}</td><td class='n'>{e(x[3])} at <b>{e(x[4])}</b></td><td>{e(x[5])}</td></tr>" for x in C.PROVEN_META)
pg = "".join(f"<tr><td>{e(x[0])}</td><td class='n'>{e(x[2])} at <b>{e(x[3])}</b></td><td>{e(x[4])}</td></tr>" for x in C.PROVEN_GOOGLE)
igh = "".join(f'''<div class="ig"><div class="igf"><iframe loading="lazy" src="https://www.instagram.com/reel/{c}/embed/" allowfullscreen scrolling="no" title="Instagram reel"></iframe></div>
<a class="iglink" href="https://www.instagram.com/reel/{c}/" target="_blank" rel="noopener">Open on Instagram ↗</a><p class="mut">{e(m)}</p><p><b>Run as an ad with this text:</b><br>{e(t)}</p>{feedback("IG-" + c, "Old reel " + m)}</div>''' for c, m, t in C.IG)
proven = f'''<section id="proven" class="camp"><div class="ch"><span class="code">Last 6 months</span><h2>What worked before, and what we keep</h2>
<p class="why">The old strategy brought leads, but they didn't book because the price came as a surprise on the call. Every ad we keep now shows the price first.</p>
<h3>Meta (Jun–Dec 2026)</h3><div class="scroll"><table class="pt2"><tr><th>Ad</th><th>Result</th><th>Now</th></tr>{pm}</table></div>
<h3>Google (Jun–Dec 2026)</h3><div class="scroll"><table class="pt2"><tr><th>Ad group</th><th>Conversions</th><th>Now</th></tr>{pg}</table></div>
<p class="mut">Google conversions count calls and form fills. Booked weddings and events are tracked separately in the CRM.</p>
<h3>Simcha's best Instagram reels, re-used with the new prices</h3></div>
<div class="igs">{igh}</div>{feedback("Proven", "What worked before")}</section>'''

intro = '''<section id="home" class="intro"><div class="hero"><img src="assets/real/w_legend1.webp" alt=""><img src="assets/real/c_holi.webp" alt=""><img src="assets/real/s_pool_kid.webp" alt=""></div>
<h1>Simcha Island · Ads Campaign Planner</h1><p class="sub">Meta + Google · December 2026 launch · for Mr. Abhishek Goyal · prepared by Alcor Getaways</p>
<div class="rule"><b>Every ad shows the price first.</b> Indore and the towns around it compare on price. In the last 6 months the ads brought leads, but most dropped off once they heard the price on the call. Now people see the price, what is included and what is extra before they enquire, so the people who call already accept it.</div>
<div class="kpis"><div><b>₹30,000</b><small>per month</small></div><div><b>50 : 50</b><small>Weddings + Corporate · Stays + New Year</small></div><div><b>200 km</b><small>Indore, Ujjain, Dewas, Bhopal, Dhar, Ratlam…</small></div></div>
<div class="scroll"><table class="pt2 plan"><tr><th>Campaign</th><th>Meta</th><th>Google</th></tr>
<tr><td>Weddings · from ₹9 L</td><td class="n">₹200</td><td class="n">₹100</td></tr><tr><td>Corporate · from ₹999</td><td class="n">₹100</td><td class="n">₹100</td></tr>
<tr><td>New Year · ₹8,500</td><td class="n">₹200</td><td class="n" rowspan="2">₹200</td></tr><tr><td>Staycation · ₹4,999</td><td class="n">₹100</td></tr>
<tr><td><b>Per day</b></td><td class="n"><b>₹600</b></td><td class="n"><b>₹400</b></td></tr></table></div>
<p class="how">How to review: play the videos, swipe the carousels, tap <b>Ad details</b> for the full text, and use the tabs at the bottom to open one campaign at a time. Every campaign has 3 options (video, carousel, picture), and each option has its own comment box. Tap <b>Submit comments</b> to send them to the Alcor team.</p><a class="next" href="#wed">Start: 💍 Weddings →</a></section>'''

nav_old = '<nav><a href="#wed">Weddings</a><a href="#corp">Corporate</a><a href="#ny">New Year</a><a href="#stay">Staycation</a><a href="#google">Google</a><a href="#proven">Past winners</a><a href="#fix">Accounts</a></nav>'
CSS = open("site.css").read() + """
.why{font-size:13px;color:#3d4554;background:#f6f3ee;border-radius:8px;padding:8px 10px;margin:10px 0 0}
.form-d{margin:-4px 0 10px}.gblock{margin-bottom:16px}.ch h3{font-size:15px;margin:14px 0 6px;color:#1f2a44}
.scroll{overflow-x:auto}.qs{background:#fff7e6;border:1px solid #f0c36d;border-radius:10px;padding:10px;margin:8px 0 10px}.stat{border-radius:12px;padding:10px 12px;margin:12px 0;font-size:14px;font-weight:600}.stat.ok{background:#eef8ef;color:#1e6b2f;border:1px solid #8fc79a}.stat.wait{background:#fff7e6;color:#8a5a00;border:1px solid #f0c36d}
.qs.done{background:#eef8ef;border-color:#8fc79a}.qs.done h5{color:#1e6b2f}.qs ul{margin:0 0 8px;padding-left:18px;font-size:13px}.qs p{font-size:13px;margin:6px 0 0}.qs .upd{background:#fff;border-radius:8px;padding:6px 8px}
.qs h5{margin:0 0 8px;font-size:14px;color:#8a5a00}.q{display:block;margin:0 0 10px;font-size:13px;line-height:1.45}.q span{display:block;margin-bottom:4px}.q input{width:100%;box-sizing:border-box}
.opt{display:flex;gap:10px;align-items:center;background:#1f2a44;color:#fff;border-radius:12px;padding:10px 12px;margin:22px 0 8px}.opt .ol{background:#c9a36a;color:#1f2a44;font-weight:800;border-radius:8px;padding:6px 10px;font-size:16px;white-space:nowrap}.opt b{display:block;font-size:18px}.opt small{opacity:.8;font-size:12px}
.opts{background:#fff;border:2px solid #c9a36a;border-radius:12px;padding:12px;margin:12px 0}.opts b{font-size:16px;color:#1f2a44}.opts small{display:block;color:#555;margin-top:8px;font-size:13px}.ochips{display:flex;gap:8px;margin-top:8px}.ochips a{flex:1;text-align:center;text-decoration:none;color:#1f2a44;background:#f6f3ee;border-radius:10px;padding:8px 4px;font-weight:700;font-size:14px}.ochips span{display:block;font-size:12px;color:#8a5a00}
nav.tabs{position:fixed;bottom:0;left:0;right:0;top:auto;z-index:30;display:flex;gap:0;padding:4px 2px calc(4px + env(safe-area-inset-bottom));background:#1f2a44;overflow:hidden;box-shadow:0 -2px 10px rgba(0,0,0,.2)}nav.tabs a{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;font-size:10px;padding:5px 1px;border-radius:10px;background:none;white-space:nowrap;letter-spacing:-.2px}nav.tabs a span{font-size:18px;line-height:1.2}nav.tabs a.on{background:#c9a36a;color:#1f2a44}
main>section{display:none}main>section.show{display:block}main{padding-bottom:90px}.next{display:block;text-align:center;background:#1f2a44;color:#fff;text-decoration:none;font-weight:700;border-radius:12px;padding:14px;margin:18px 0}
table.pt2{width:100%;border-collapse:collapse;font-size:13px;background:#fff}table.pt2 th{text-align:left;background:#1f2a44;color:#fff;padding:6px;font-weight:600}
table.pt2 td{padding:6px;border-bottom:1px solid #eee;vertical-align:top}table.pt2 td.n{white-space:nowrap;text-align:right}table.plan{margin:10px 0;border-radius:10px;overflow:hidden}
"""
JS = open("site.js").read()
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Simcha Island · Ads Campaign Planner · Dec 2026</title><meta name="theme-color" content="#1f2a44"><style>{CSS}</style></head><body>
<main>{intro}{''.join(secs)}{google}{proven}<footer>Prepared by Alcor Getaways · 4 Dec 2026 · Prices from Crafted Celebrations' creatives shared on 30 Nov 2026 and the current landing pages. Photos are Simcha Island's own, from craftedcelebration.in and its landing pages.</footer></main>
{tabbar}<script>{JS}</script></body></html>'''

D = "/home/claude/planner2/Campaign_Planner"
shutil.rmtree("/home/claude/planner2", ignore_errors=True); os.makedirs(D + "/assets/real")
open(D + "/index.html", "w").write(page)
used = set(re.findall(r'assets/([\w\.]+\.(?:jpg|mp4))', page))
for f in used:
    src = f"img/{f}" if os.path.exists(f"img/{f}") else f
    if os.path.exists(src): shutil.copy(src, f"{D}/assets/{f}")
    else: print("MISSING", f)
real = sorted(set(re.findall(r'assets/real/(\w+)\.webp', page)))
missing = [r for r in real if r not in C.REAL]
assert not missing, missing
sh = "set -e; cd /opt/apps/cc-main-site/html/Campaign_Planner/assets/real\n" + "".join(f"curl -sfL -o {n}.webp '{C.REAL[n]}'\n" for n in real) + "ls | wc -l\n"
open("/home/claude/planner2/fetch_real.sh", "w").write(sh)
print("ok", len(page), "real", len(real), "local", sorted(used))
