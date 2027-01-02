import os, re, urllib.parse
S='_site'
def read(p):
 return open(p,encoding='utf-8',errors='ignore').read() if os.path.exists(p) else ''
def write(p,t):
 os.makedirs(os.path.dirname(p) or '.',exist_ok=True); open(p,'w',encoding='utf-8').write(t)
def meta(t,desc,title=None):
 t=re.sub(r'(<meta[^>]+(?:name|property)=["\'](?:description|og:description|twitter:description)["\'][^>]+content=)["\'][^"\']*["\']',r'\g<1>"'+desc+'"',t,flags=re.I)
 t=re.sub(r'(<meta[^>]+content=)["\'][^"\']*["\']([^>]+(?:name|property)=["\'](?:description|og:description|twitter:description)["\'])',r'\g<1>"'+desc+r'"\g<2>',t,flags=re.I)
 if title:
  t=re.sub(r'<title>.*?</title>','<title>'+title+'</title>',t,count=1,flags=re.I|re.S)
  t=re.sub(r'(<meta[^>]+(?:property|name)=["\'](?:og:title|twitter:title)["\'][^>]+content=)["\'][^"\']*["\']',r'\g<1>"'+title+'"',t,flags=re.I)
 return t
def insert_main(t,html,marker):
 if marker in t: return t
 if '</main>' in t: return t.replace('</main>',html+'</main>',1)
 if '<footer' in t: return re.sub(r'<footer',html+'<footer',t,count=1)
 return t.replace('</body>',html+'</body>',1)
TABLE_CSS='<style>.pch-table{max-width:1100px;margin:40px auto;padding:0 20px;font-family:Arial,sans-serif}.pch-table table{width:100%;border-collapse:collapse;background:#fff}.pch-table th,.pch-table td{border:1px solid #d8d2c4;padding:12px;text-align:left;vertical-align:top}.pch-table th{background:#173f35;color:#fff}.pch-preview{max-width:760px;margin:28px auto;padding:0 20px}.pch-preview img{width:100%;height:auto;border-radius:18px;box-shadow:0 12px 35px rgba(0,0,0,.18)}</style>'
def design_table(name,rows):
 body=''.join('<tr><td><strong>'+a+'</strong></td><td>'+b+'</td><td>'+c+'</td><td>'+d+'</td><td>'+e+'</td></tr>' for a,b,c,d,e in rows)
 return TABLE_CSS+'<section class="pch-table" data-pch="design-table"><h2>'+name+' design and print specifications</h2><p>Use this table before printing so the finished card, fold, paper and envelope match. Print at 100% (Actual size), test one sheet first, score lightly on the fold line, then fold once.</p><div style="overflow-x:auto"><table><thead><tr><th>Design / use</th><th>Finished size</th><th>Fold</th><th>Paper</th><th>Envelope</th></tr></thead><tbody>'+body+'</tbody></table></div><p>Recommended paper is smooth matte cardstock around 200-300 gsm if your printer supports it; thinner paper also works for a hand-delivered card. Leave the inside blank for a handwritten message unless the design states otherwise.</p></section>'
STD=[('Classic folded card','5 x 7 in / A5','Fold once, portrait','US Letter or A4 matte cardstock, 200-300 gsm','A7 (5.25 x 7.25 in)'),('Funny / message-led card','5 x 7 in / A5','Fold once, portrait','US Letter or A4 matte cardstock, 200-300 gsm','A7 (5.25 x 7.25 in)'),('Flat note / gift enclosure','5 x 7 in / A5 or trimmed to design','No fold, or fold once if printed as folded card','US Letter or A4 cardstock','A7, or attach to gift with ribbon')]
CATS={'christmas-cards':'Christmas cards','new-year-cards':'New Year cards','birthday-cards':'Birthday cards','thank-you-cards':'Thank-you cards','wedding-cards':'Wedding cards','valentine-cards':'Valentine cards','anniversary-cards':'Anniversary cards','sympathy-cards':'Sympathy cards','baby-shower':'Baby shower cards','free-cards':'Free printable cards'}
# Homepage: New Year first in meta
p=S+'/index.html'; t=read(p)
if t:
 t=meta(t,'Printable New Year 2027 cards first, plus free printable cards for birthdays, thank-you notes, weddings and holidays. Print at home on US Letter or A4, fold once to 5x7 in / A5.')
 write(p,t)
# Free cards: evergreen title/meta/intro
p=S+'/free-cards.html'; t=read(p)
if t:
 t=meta(t,'Free printable cards for New Year, birthdays, thank-you notes and holidays. Original PrintCardHub designs to print at home on US Letter or A4 and fold to 5x7 in / A5.','Free Printable Cards for Every Occasion | PrintCardHub')
 t=t.replace('Free Printable Christmas Cards','Free Printable Cards for Every Occasion')
 t=insert_main(t,design_table('Free printable cards',STD),'data-pch="design-table"')
 write(p,t)

# v23 png pin images
try:
 import urllib.request
 for _f,_c,_t in [('pin-coloring','fff3e0','Cozy+Coloring+Pages%0A12+bold+and+easy+pages%0A%244.99'),('pin-journal','e8f5e9','2027+Journal+Prompts%0A36+gentle+prompts%0A%244.99'),('pin-bundle','fff8e1','2027+Planner+Bundle%0A4+planners+in+one%0A%249.99'),('pin-ai','e3f2fd','AI+Prompt+Pack%0A60+prompts+for+sellers%0A%247.99'),('pin-workbook','f3e5f5','Plan+Your+Week%0A7-lesson+workbook%0A%246.99')]:
  _d=urllib.request.urlopen('https://placehold.co/1000x1500/'+_c+'/263238/png?text='+_t+'&font=playfair-display',timeout=20).read()
  open(S+'/'+_f+'.png','wb').write(_d)
 for _fn in ['index.html','planners.html','cozy-coloring.html','journal-prompts.html','planner-bundle.html','ai-prompt-pack.html','plan-your-week.html']:
  _p=S+'/'+_fn;_h=read(_p)
  for _k,_v in {'Cozy+Coloring+Pages':'/pin-coloring.png','2027+Journal+Prompts':'/pin-journal.png','2027+Planner+Bundle':'/pin-bundle.png','AI+Prompt+Pack':'/pin-ai.png','Plan+Your+Week':'/pin-workbook.png'}.items(): _h=re.sub(r"https://placehold\.co/[^']*text="+re.escape(_k)+r"[^']*",_v,_h)
  _h=_h.replace('pin-coloring.svg','pin-coloring.png').replace('pin-journal.svg','pin-journal.png').replace('pin-bundle.svg','pin-bundle.png').replace('pin-ai.svg','pin-ai.png').replace('pin-workbook.svg','pin-workbook.png')
  if _h: write(_p,_h)
except Exception:
 pass

# v21 landing pages + pin image fix
try:
 _orig_insert=insert_main
 def insert_main(t,html,marker):
  for _k,_v in {'Cozy+Coloring+Pages':'/pin-coloring.svg','2027+Journal+Prompts':'/pin-journal.svg','2027+Planner+Bundle':'/pin-bundle.svg','AI+Prompt+Pack':'/pin-ai.svg','Plan+Your+Week':'/pin-workbook.svg'}.items(): html=re.sub(r"https://placehold\.co/[^']*text="+re.escape(_k)+r"[^']*",_v,html)
  return _orig_insert(t,html,marker)
 for _slug,_img,_name,_desc,_pr,_g in [('cozy-coloring','pin-coloring.svg','Cozy Coloring Pages','12 bold and easy printable coloring pages for slow evenings. Print at home on US Letter or A4.','4.99','cozy-coloring-pages'),('journal-prompts','pin-journal.svg','2027 Journal Prompts','36 gentle journal prompts with lined writing space for a calmer, clearer year.','4.99','2027-journal-prompts'),('planner-bundle','pin-bundle.svg','2027 Planner Bundle','January planner, vision board, budget planner and habit tracker in one bundle.','9.99','2027-planner-bundle'),('ai-prompt-pack','pin-ai.svg','Printable Seller AI Prompt Pack','60 original prompts for product ideas, listings, Pinterest and SEO.','7.99','printable-seller-ai-prompts'),('plan-your-week','pin-workbook.svg','Plan Your Week Workbook','A 7-lesson printable workbook course for calmer, clearer weeks.','6.99','plan-your-week-workbook')]:
  write(S+'/'+_slug+'.html',"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>"+_name+" | PrintCardHub</title><meta name='description' content='"+_desc+" $"+_pr+" on Gumroad.'><meta property='og:image' content='https://printcardhub.github.io/"+_img+"'></head><body style='font-family:Arial;max-width:760px;margin:40px auto;padding:0 20px;color:#263238'><p><a href='/'>PrintCardHub</a></p><h1>"+_name+"</h1><img src='/"+_img+"' alt='"+_name+"' width='500' height='750' style='max-width:100%;height:auto'><p>"+_desc+"</p><p><strong>$"+_pr+"</strong></p><p><a href='https://freelanceclientkit.gumroad.com/l/"+_g+"'>Buy on Gumroad</a></p></body></html>")
except Exception:
 pass

# v20 portrait pin images
try:
 _pins=[('pin-coloring.svg','#fff3e0','Cozy Coloring','Pages','12 bold and easy pages','$4.99'),('pin-journal.svg','#e8f5e9','2027 Journal','Prompts','36 gentle prompts','$4.99'),('pin-bundle.svg','#fff8e1','2027 Planner','Bundle','4 planners in one','$9.99'),('pin-ai.svg','#e3f2fd','AI Prompt Pack','for Sellers','60 original prompts','$7.99'),('pin-workbook.svg','#f3e5f5','Plan Your','Week','7-lesson workbook','$6.99')]
 for _f,_bg,_a,_b,_c,_pr in _pins:
  write(S+'/'+_f,"<svg xmlns='http://www.w3.org/2000/svg' width='1000' height='1500'><rect width='1000' height='1500' fill='"+_bg+"'/><rect x='60' y='60' width='880' height='1380' fill='none' stroke='#263238' stroke-width='6'/><text x='500' y='560' font-family='Georgia' font-size='92' text-anchor='middle' fill='#263238'>"+_a+"</text><text x='500' y='680' font-family='Georgia' font-size='92' text-anchor='middle' fill='#263238'>"+_b+"</text><text x='500' y='820' font-family='Arial' font-size='44' text-anchor='middle' fill='#455a64'>"+_c+"</text><text x='500' y='960' font-family='Arial' font-size='64' font-weight='bold' text-anchor='middle' fill='#263238'>"+_pr+"</text><text x='500' y='1120' font-family='Arial' font-size='36' text-anchor='middle' fill='#455a64'>PrintCardHub - print at home</text></svg>")
 _map={'Cozy+Coloring+Pages':'/pin-coloring.svg','2027+Journal+Prompts':'/pin-journal.svg','2027+Planner+Bundle':'/pin-bundle.svg','AI+Prompt+Pack':'/pin-ai.svg','Plan+Your+Week':'/pin-workbook.svg'}
 for _fn in ['index.html','planners.html']:
  _p=S+'/'+_fn;_h=read(_p)
  for _k,_v in _map.items(): _h=re.sub(r"https://placehold\.co/[^']*text="+re.escape(_k)+r"[^']*",_v,_h)
  if _h: write(_p,_h)
except Exception:
 pass

# v19 new products section
try:
 _new="<section data-pch='new-products' style='max-width:1100px;margin:40px auto;padding:0 20px;font-family:Arial'><h2>New at PrintCardHub</h2><div style='display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:18px'>"+''.join(["<article><img src='https://placehold.co/1000x1500/"+c+"/263238/png?text="+u+"&font=playfair-display' alt='"+n+"' style='width:100%;height:auto'><h3>"+n+"</h3><p>"+d+"</p><p><strong>$"+pr+"</strong></p><p><a href='https://freelanceclientkit.gumroad.com/l/"+s+"'>Buy on Gumroad</a></p></article>" for n,d,pr,s,c,u in [('Cozy Coloring Pages','12 bold and easy printable pages.','4.99','cozy-coloring-pages','fff3e0','Cozy+Coloring+Pages'),('2027 Journal Prompts','36 gentle prompts with lined space.','4.99','2027-journal-prompts','e8f5e9','2027+Journal+Prompts'),('2027 Planner Bundle','January, vision board, budget and habit planners.','9.99','2027-planner-bundle','fff8e1','2027+Planner+Bundle'),('Printable Seller AI Prompt Pack','60 prompts for ideas, listings, Pinterest and SEO.','7.99','printable-seller-ai-prompts','e3f2fd','AI+Prompt+Pack'),('Plan Your Week Workbook','7 lessons for calmer, clearer weeks.','6.99','plan-your-week-workbook','f3e5f5','Plan+Your+Week')]])+"</div></section>"
 for _fn in ['index.html','planners.html']:
  _p=S+'/'+_fn;_h=read(_p)
  if _h: write(_p,insert_main(_h,_new,'new-products'))
except Exception:
 pass


# v18: IndexNow key, sitemap refresh, preview insertion fallback
try:
 write(S+'/pch2027a1b2c3d4e5f6a7b8c9d0e1f2a3.txt','pch2027a1b2c3d4e5f6a7b8c9d0e1f2a3')
 _sm=read(S+'/sitemap.xml')
 if _sm: write(S+'/sitemap.xml',_sm.replace('2026-12-28','2027-01-01'))
 for _fn,_img,_alt in [('planners.html','preview-planners.svg','2027 printable planners preview'),('free-cards.html','preview-cards.svg','Printable greeting cards preview'),('index.html','preview-home.svg','PrintCardHub printable cards and planners preview')]:
  _p=S+'/'+_fn;_h=read(_p)
  if _h and _img not in _h: write(_p,insert_main(_h,"<figure style='text-align:center'><img src='"+_img+"' alt='"+_alt+"' width='1000' height='1500' loading='lazy' style='max-width:420px;width:100%;height:auto'></figure>",_img))
except Exception:
 pass

# v9: add 2027 Reading Tracker card to planners (idempotent)
try:
 _pp=S+'/planners.html';_ph=read(_pp);_slug='2027-reading-tracker-book-log-printable'
 if _ph and _slug not in _ph:
  _card='<article><h3>2027 Reading Tracker &amp; Book Log Printable</h3><p>Set a 2027 reading goal, log up to 60 books with star ratings, write reviews and save favourite quotes. 12-page PDF, US Letter/A4, reprint log pages as needed. Personal use, instant download, digital only.</p><p>$4.99</p><p><a href="https://freelanceclientkit.gumroad.com/l/2027-reading-tracker-book-log-printable">BUY — 2027 READING TRACKER, $4.99</a></p></article>'
  _pat=re.compile(r'(<a[^>]+2027-habit-tracker-goal-planner-printable[^>]*>.*?</a>\s*(?:</p>\s*)?(?:</article>)?)',re.I|re.S)
  _new,_n=_pat.subn(lambda m:m.group(1)+_card,_ph,count=1)
  if _n:write(_pp,_new)
except Exception:
 pass

# v6 free order common ancestor
p=S+'/free-cards.html'; t=read(p)
if t and 'free-order-6' not in t:
 js='<script data-pch="free-order-6">(function(){var h=[].slice.call(document.querySelectorAll("h3"));var ny=h.find(function(e){return e.textContent.indexOf("Free Happy New Year Card")>-1});var ch=h.find(function(e){return e.textContent.indexOf("3 Designs")>-1});if(!ny||!ch)return;function anc(e){var a=[];while(e){a.push(e);e=e.parentElement}return a}var A=anc(ny),B=anc(ch);var common=A.find(function(e){return B.indexOf(e)>-1&&e!==document.body&&e!==document.documentElement});if(!common)return;var a=ny;while(a.parentElement!==common)a=a.parentElement;var b=ch;while(b.parentElement!==common)b=b.parentElement;a.style.order="-1";common.insertBefore(a,b)})();</script>'
 write(p,t.replace('</body>',js+'</body>',1))
print('v6 done')
# Category design tables
for slug,name in CATS.items():
 p=S+'/'+slug+'.html'; t=read(p)
 if t and slug!='free-cards':
  t=insert_main(t,design_table(name,STD),'data-pch="design-table"'); write(p,t)
# New Year preview image (original inline SVG preview)
p=S+'/new-year-cards.html'; t=read(p)
if t and 'data-pch="ny-preview"' not in t:
 svg="<svg xmlns='http://www.w3.org/2000/svg' width='1200' height='800' viewBox='0 0 1200 800'><rect width='1200' height='800' fill='#10243e'/><circle cx='210' cy='170' r='8' fill='#f6c453'/><circle cx='980' cy='150' r='10' fill='#f6c453'/><circle cx='860' cy='260' r='6' fill='#ffffff'/><circle cx='330' cy='300' r='6' fill='#ffffff'/><path d='M600 90 L635 210 L760 150 L665 245 L790 260 L665 300 L740 400 L625 330 L600 460 L575 330 L460 400 L535 300 L410 260 L535 245 L440 150 L565 210 Z' fill='#f6c453' opacity='.9'/><text x='600' y='560' text-anchor='middle' font-family='Georgia,serif' font-size='92' fill='#ffffff'>Happy New Year</text><text x='600' y='660' text-anchor='middle' font-family='Georgia,serif' font-size='110' fill='#f6c453'>2027</text><text x='600' y='730' text-anchor='middle' font-family='Arial' font-size='30' fill='#dbe7f5'>Printable card preview - PrintCardHub</text></svg>"
 src='data:image/svg+xml;charset=utf-8,'+urllib.parse.quote(svg)
 preview='<figure class="pch-preview" data-pch="ny-preview"><img src="'+src+'" alt="Preview of an original Happy New Year 2027 printable card with gold fireworks on a navy background" width="1200" height="800" loading="eager"><figcaption>Preview: original Happy New Year 2027 card artwork. The printable file prints on US Letter or A4 and folds once to 5 x 7 in / A5 for an A7 envelope.</figcaption></figure>'
 t=re.sub(r'(</h1>)',r'\g<1>'+preview,t,count=1,flags=re.I)
 write(p,t)
# AdSense-ready trust pages: add clear sections, keep existing professional pages
p=S+'/privacy.html'; t=read(p)
if t:
 t=insert_main(t,'<section data-pch="ads-privacy"><h2>Advertising and cookies</h2><p>PrintCardHub may use Google AdSense or similar advertising services in future. Advertising partners may use cookies or similar technologies to serve and measure ads, including personalised ads where permitted. You can manage Google ad personalisation in Google Ads Settings and learn about choices at aboutads.info. We do not ask visitors to click ads, and we do not use fake traffic or invalid clicks.</p><h2>What we collect</h2><p>We only receive information you choose to send by email, plus basic technical logs from hosting and security providers. Purchases and downloads are handled by Gumroad under its own privacy policy.</p><p>Last updated: 28 December 2026.</p></section>','data-pch="ads-privacy"')
 write(p,t)
p=S+'/about.html'; t=read(p)
if t:
 t=insert_main(t,'<section data-pch="about-evergreen"><h2>Original, evergreen card library</h2><p>PrintCardHub creates original printable cards for New Year, birthdays, thank-you notes, weddings, sympathy, anniversaries and seasonal occasions. Each collection is written and designed for home printing, with clear paper, fold and envelope guidance so visitors can make a real card without specialist equipment.</p><p>We do not publish fake reviews or ratings. Product prices and downloads are shown on the linked Gumroad pages.</p></section>','data-pch="about-evergreen"')
 write(p,t)
p=S+'/contact.html'; t=read(p)
if t:
 t=insert_main(t,'<section data-pch="contact-help"><h2>Before you write</h2><p>For a download or payment problem, include the Gumroad order email and product name (never send card details or passwords). For a printing problem, tell us your paper size (US Letter or A4), printer model and whether you printed at 100% / Actual size. We read every message and reply as soon as practical.</p></section>','data-pch="contact-help"')
 write(p,t)
# Terms page (new)
terms='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Terms of Use | PrintCardHub</title><meta name="description" content="PrintCardHub terms of use for printable cards: personal use, printing, downloads, refunds via Gumroad, advertising and acceptable use."><link rel="canonical" href="https://printcardhub.github.io/terms"><style>body{margin:0;font-family:Arial,sans-serif;color:#24312d;background:#f7f3ea;line-height:1.65}header,footer{background:#fff;border-bottom:1px solid #ddd;padding:18px 24px}nav a{margin-right:18px;color:#173f35;font-weight:700;text-decoration:none}main{max-width:880px;margin:0 auto;padding:42px 22px}h1,h2{font-family:Georgia,serif;color:#173f35}</style></head><body><header><nav><a href="/">Home</a><a href="/free-cards">Free Cards</a><a href="/new-year-cards">New Year Cards</a><a href="/about">About</a><a href="/contact">Contact</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a></nav></header><main><h1>Terms of Use</h1><p>Last updated: 28 December 2026. By using PrintCardHub you agree to these terms.</p><h2>Printable files and personal use</h2><p>Free and paid PrintCardHub designs are for your personal, non-commercial use. You may print copies for yourself and to give as physical cards. You may not resell, redistribute, upload or share the digital files, or claim the artwork as your own.</p><h2>Printing</h2><p>Cards are designed for US Letter or A4 paper and normally fold once to 5 x 7 in / A5 for an A7 envelope, unless a product page says otherwise. Print at 100% (Actual size) and test one sheet first. Colours may vary by printer, paper and screen.</p><h2>Purchases and downloads</h2><p>Paid products are sold and delivered through Gumroad. Gumroad handles payment, download delivery and its own terms and refund process. PrintCardHub does not receive your full card details.</p><h2>Advertising</h2><p>This site may display advertising, including Google AdSense, in future. Please do not click ads to support us; invalid clicks and fake traffic are prohibited. See our <a href="/privacy">Privacy Policy</a> for cookie and advertising information.</p><h2>Content and availability</h2><p>We work to keep descriptions, sizes and prices accurate, but pages may change. No rating or review is published unless it is genuine. The site is provided as available, without a guarantee that every file will suit every printer.</p><h2>Contact</h2><p>Questions about these terms: use the <a href="/contact">Contact page</a>.</p></main><footer><a href="/about">About</a> <a href="/contact">Contact</a> <a href="/privacy">Privacy</a> <a href="/terms">Terms</a></footer></body></html>'''
write(S+'/terms.html',terms)
# ads.txt: correct placeholder only, never invent a publisher ID
write(S+'/ads.txt','# PrintCardHub ads.txt - add the real Google AdSense publisher line after approval, for example:\n# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n')
# Clean navigation: add Terms after Privacy everywhere; strip any aggregateRating schema
for root,dirs,files in os.walk(S):
 for f in files:
  if f.endswith('.html'):
   p=os.path.join(root,f); t=read(p); o=t
   t=re.sub(r',?\s*"aggregateRating"\s*:\s*\{[^}]*\}','',t)
   if '/terms' not in t:
    t=re.sub(r'(<a[^>]+href=["\'][^"\']*privacy[^"\']*["\'][^>]*>.*?</a>)',r'\g<1> <a href="/terms">Terms</a>',t,count=1,flags=re.I|re.S)
   if t!=o: write(p,t)
# Sitemap: add terms, refresh dates
p=S+'/sitemap.xml'; t=read(p)
if t:
 if '/terms</loc>' not in t:
  t=t.replace('</urlset>','<url><loc>https://printcardhub.github.io/terms</loc><lastmod>2026-12-28</lastmod><changefreq>yearly</changefreq><priority>0.4</priority></url></urlset>')
 t=t.replace('2026-12-27','2026-12-28')
 write(p,t)
print('patch_site: done')

# 2026-12-30 daily fixes: planners, evergreen homepage/free-cards, card-studio slash
p=S+'/planners.html'; t=read(p)
if t and '2027-budget-bill-planner-printable' not in t:
 cards='<section data-pch="planners-2026-12-30"><h2>New 2027 planners</h2><article><h3>2027 Budget &amp; Bill Planner Printable</h3><p>Plan monthly budgets and track bills through 2027. 12-page PDF, US Letter/A4, reprint monthly. Personal use, instant download, digital only.</p><p>$5.99</p><a href="https://freelanceclientkit.gumroad.com/l/2027-budget-bill-planner-printable">BUY — 2027 BUDGET &amp; BILL PLANNER, $5.99</a></article><article><h3>2027 Habit Tracker &amp; Goal Planner Printable</h3><p>Track habits and goals through 2027. 10-page PDF, US Letter/A4, reprint monthly. Personal use, instant download, digital only.</p><p>$4.99</p><a href="https://freelanceclientkit.gumroad.com/l/2027-habit-tracker-goal-planner-printable">BUY — 2027 HABIT TRACKER, $4.99</a></article></section>'
 schema='<script type="application/ld+json">{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"Product","name":"2027 Budget & Bill Planner Printable","offers":{"@type":"Offer","price":"5.99","priceCurrency":"USD","url":"https://freelanceclientkit.gumroad.com/l/2027-budget-bill-planner-printable"}},{"@type":"Product","name":"2027 Habit Tracker & Goal Planner Printable","offers":{"@type":"Offer","price":"4.99","priceCurrency":"USD","url":"https://freelanceclientkit.gumroad.com/l/2027-habit-tracker-goal-planner-printable"}}]}</script>'
 t=t.replace('</head>',schema+'</head>',1)
 t=insert_main(t,cards,'data-pch="planners-2026-12-30"')
 write(p,t)
p=S+'/index.html'; t=read(p)
if t:
 t=re.sub(r'href=(["\'])[^"\']*christmas-cards[^"\']*\1([^>]*>\s*)Shop Christmas Cards',r'href="/new-year-cards"\2Shop New Year &amp; Evergreen Cards',t,count=1)
 t=t.replace('Shop Christmas Cards','Shop New Year &amp; Evergreen Cards',1)
 t=t.replace('Get free Christmas cards','Get free New Year &amp; evergreen cards',1)
 t=t.replace('Printable Christmas &amp; New Year cards','Printable New Year &amp; evergreen cards',1)
 t=t.replace('Printable Christmas & New Year cards','Printable New Year & evergreen cards',1)
 t=t.replace('Christmas cards, New Year cards and printable sets','New Year cards, evergreen cards, planners and printable sets',1)
 write(p,t)
p=S+'/free-cards.html'; t=read(p)
if t and 'data-pch="free-order"' not in t:
 js='<script data-pch="free-order">document.addEventListener("DOMContentLoaded",function(){var h=[].slice.call(document.querySelectorAll("h3"));var ny=h.find(function(e){return e.textContent.indexOf("Free Happy New Year Card")>-1});var ch=h.find(function(e){return e.textContent.indexOf("3 Designs")>-1});if(!ny||!ch)return;var a=ny,b=ch;while(a&&b&&a.parentElement!==b.parentElement){a=a.parentElement;b=b.parentElement}if(a&&b&&a.parentElement)a.parentElement.insertBefore(a,b)});</script>'
 t=t.replace('</body>',js+'</body>',1); write(p,t)
os.makedirs(S+'/card-studio',exist_ok=True)
write(S+'/card-studio/index.html','<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Card Studio | PrintCardHub</title><link rel="canonical" href="https://printcardhub.github.io/card-studio"><meta http-equiv="refresh" content="0; url=/card-studio"></head><body><p><a href="/card-studio">Open the PrintCardHub Card Studio</a></p><script>location.replace("/card-studio")</script></body></html>')
p=S+'/sitemap.xml'; t=read(p)
if t and 'card-studio/</loc>' not in t:
 t=t.replace('</urlset>','<url><loc>https://printcardhub.github.io/card-studio/</loc><lastmod>2026-12-30</lastmod></url></urlset>')
 write(p,t)
print('patch_site 2026-12-30: done')

# correction: uppercase CTA + robust free-cards reorder
p=S+'/index.html'; t=read(p)
if t:
 t=re.sub(r'(<a[^>]+href=)["\'][^"\']*christmas-cards[^"\']*["\']([^>]*>\s*)SHOP CHRISTMAS CARDS',r'\g<1>"/new-year-cards"\g<2>SHOP NEW YEAR &amp; EVERGREEN CARDS',t,count=1)
 t=t.replace('SHOP CHRISTMAS CARDS','SHOP NEW YEAR &amp; EVERGREEN CARDS',1)
 write(p,t)
p=S+'/free-cards.html'; t=read(p)
if t and 'free-order-2' not in t:
 js='<script data-pch="free-order-2">(function(){function find(s){return [].slice.call(document.querySelectorAll("h3")).find(function(e){return e.textContent.indexOf(s)>-1})}function anc(e){var a=[];while(e){a.push(e);e=e.parentElement}return a}var ny=find("Free Happy New Year Card"),ch=find("3 Designs");if(!ny||!ch)return;var A=anc(ny),B=anc(ch),common=A.find(function(e){return B.indexOf(e)>-1});if(!common)return;var a=ny;while(a.parentElement!==common)a=a.parentElement;var b=ch;while(b.parentElement!==common)b=b.parentElement;common.insertBefore(a,b)})();</script>'
 t=t.replace('</body>',js+'</body>',1); write(p,t)
print('patch_site 2026-12-30 correction: done')

# v3: global CTA text + free order via download links
for fn,old,new in [('index.html','Shop Christmas cards','Shop New Year &amp; Evergreen Cards'),('index.html','SHOP CHRISTMAS CARDS','SHOP NEW YEAR &amp; EVERGREEN CARDS'),('index.html','Shop Christmas Cards','Shop New Year &amp; Evergreen Cards')]:
 p=S+'/'+fn; t=read(p)
 if t: write(p,t.replace(old,new))
p=S+'/free-cards.html'; t=read(p)
if t and 'free-order-3' not in t:
 js='<script data-pch="free-order-3">(function(){var ls=[].slice.call(document.querySelectorAll("a"));var ny=ls.find(function(e){return e.textContent.indexOf("NEW YEAR CARD")>-1});var ch=ls.find(function(e){return e.textContent.indexOf("3 CHRISTMAS")>-1});if(!ny||!ch)return;function card(e){var x=e;for(var i=0;i<6&&x.parentElement;i++){x=x.parentElement;if(x.querySelectorAll("h3").length===1&&x.textContent.length>80)return x}return e}var a=card(ny),b=card(ch);if(a.parentElement===b.parentElement)b.parentElement.insertBefore(a,b);else if(b.parentNode)b.parentNode.insertBefore(a,b)})();</script>'
 write(p,t.replace('</body>',js+'</body>',1))
print('v3 done')

# v4 swap free-cards articles in HTML
p=S+'/free-cards.html'; t=read(p)
arts=list(re.finditer(r'<article\b.*?</article>',t,re.S|re.I))
if len(arts)>=2 and 'Christmas' in arts[0].group(0) and 'New Year' in arts[1].group(0):
 a,b=arts[0],arts[1]; t=t[:a.start()]+b.group(0)+t[a.end():b.start()]+a.group(0)+t[b.end():]; write(p,t)
print('v4 done',len(arts))

# v5 free order via grid order
p=S+'/free-cards.html'; t=read(p)
if t and 'free-order-5' not in t:
 js='<script data-pch="free-order-5">(function(){function find(s){return [].slice.call(document.querySelectorAll("h3")).find(function(e){return e.textContent.indexOf(s)>-1})}function card(e){var x=e;while(x.parentElement){var d=getComputedStyle(x.parentElement).display;if(d==="grid"||d==="flex")return x;x=x.parentElement}return e}var ny=find("Free Happy New Year Card"),ch=find("3 Designs");if(!ny||!ch)return;var a=card(ny),b=card(ch);a.style.order="-1";b.style.order="0";if(a.parentElement===b.parentElement)a.parentElement.insertBefore(a,b)})();</script>'
 write(p,t.replace('</body>',js+'</body>',1))
print('v5 done')

# v7 swap Christmas/New Year free card segments in HTML at build time
p=S+'/free-cards.html'; t=read(p)
if t:
 hs=[m.start() for m in re.finditer(r'<h3\b',t,re.I)]
 ci=[i for i,s in enumerate(hs) if '3 Designs' in t[s:s+300]]
 ni=[i for i,s in enumerate(hs) if 'Free Happy New Year Card' in t[s:s+300]]
 if ci and ni and ni[0]==ci[0]+1:
  a,b=hs[ci[0]],hs[ni[0]]
  c=hs[ni[0]+1] if ni[0]+1<len(hs) else len(t)
  t=t[:a]+t[b:c]+t[a:b]+t[c:]
  write(p,t)
  print('v7 swapped free cards')
 else:
  print('v7 no swap',ci,ni,len(hs))

# v8 swap free card banner labels to match v7 order
p=S+'/free-cards.html'; t=read(p)
if t:
 t=t.replace('Free Christmas Cards','@@PCHNY@@',1).replace('Free New Year Card','Free Christmas Cards',1).replace('@@PCHNY@@','Free New Year Card',1)
 write(p,t)
print('v8 done')

# v10: reading tracker after budget/habit insertion (idempotent)
try:
 _pp=S+'/planners.html';_ph=read(_pp);_slug='2027-reading-tracker-book-log-printable'
 if _ph and _slug not in _ph:
  _card='<article><h3>2027 Reading Tracker &amp; Book Log Printable</h3><p>Set a 2027 reading goal, log up to 60 books with star ratings, write reviews and save favourite quotes. 12-page PDF, US Letter/A4, reprint log pages as needed. Personal use, instant download, digital only.</p><p>$4.99</p><p><a href="https://freelanceclientkit.gumroad.com/l/2027-reading-tracker-book-log-printable">BUY — 2027 READING TRACKER, $4.99</a></p></article>'
  _pat=re.compile(r'(<a[^>]+2027-habit-tracker-goal-planner-printable[^>]*>.*?</a>\s*(?:</p>\s*)?(?:</article>)?)',re.I|re.S)
  _ph,_n=_pat.subn(lambda m:m.group(1)+_card,_ph,count=1)
  if _n and 'ItemList' in _ph:
   _entry=',{"@type":"Product","name":"2027 Reading Tracker & Book Log Printable","offers":{"@type":"Offer","price":"4.99","priceCurrency":"USD","url":"https://freelanceclientkit.gumroad.com/l/2027-reading-tracker-book-log-printable"}}'
   _ph=_ph.replace('}}]}</script>','}}'+_entry+']}</script>',1)
  if _n:write(_pp,_ph)
except Exception:
 pass

# v11: fix funny New Year slug (website had funny-happy-..., Gumroad is funny-new-year-2027-cards)
try:
 for _root,_dirs,_files in os.walk(S):
  for _fn in _files:
   if _fn.endswith('.html'):
    _fp=os.path.join(_root,_fn);_fh=read(_fp)
    if _fh and 'funny-happy-new-year-cards-2027' in _fh:write(_fp,_fh.replace('funny-happy-new-year-cards-2027','funny-new-year-2027-cards'))
except Exception:
 pass

# v12: fix 3 related Gumroad slugs on new-year page (all verified 404 -> live candidates)
try:
 _fixes=[(r'christmas-new-year-bundle(?![-\w])','christmas-new-year-card-mega-bundle'),(r'printable-christmas-cards(?![-\w])','printable-christmas-cards-10-designs'),(r'gift-tags-cards(?![-\w])','christmas-gift-tags-cards-pack')]
 for _root,_dirs,_files in os.walk(S):
  for _fn in _files:
   if _fn.endswith('.html'):
    _fp=os.path.join(_root,_fn);_fh=read(_fp);_orig=_fh
    if _fh:
     for _old,_new in _fixes:_fh=re.sub(_old,_new,_fh)
     if _fh!=_orig:write(_fp,_fh)
except Exception:
 pass

# v13: homepage CTA to planners + meal planner card (2027-01-01)
try:
 _ip=S+'/index.html';_ih=read(_ip)
 if _ih and 'SHOP NEW YEAR &amp; EVERGREEN CARDS' in _ih or 'SHOP NEW YEAR & EVERGREEN CARDS' in _ih:
  def _cta(m):
   a=m.group(0);a=re.sub(r'href=(["\'])(?:/?christmas-cards|christmas-cards\.html)\1',r'href=\1planners\1',a,count=1);a=a.replace('SHOP NEW YEAR &amp; EVERGREEN CARDS','SHOP PLANNERS &amp; EVERGREEN CARDS').replace('SHOP NEW YEAR & EVERGREEN CARDS','SHOP PLANNERS & EVERGREEN CARDS');return a
  _ih2=re.sub(r'<a\b[^>]*>\s*SHOP NEW YEAR &(?:amp;)? EVERGREEN CARDS\s*</a>',_cta,_ih,count=1,flags=re.I)
  if _ih2!=_ih:write(_ip,_ih2)
except Exception:
 pass
try:
 _pp=S+'/planners.html';_ph=read(_pp);_slug='weekly-meal-planner-grocery-list-printable'
 if _ph and _slug not in _ph:
  _card='<article><h3>Weekly Meal Planner &amp; Grocery List Printable</h3><p>Plan breakfast, lunch and dinner for the whole week, then shop once with the matching grocery list. 12 printable pages, US Letter/A4, reprint the weekly pages as needed. Personal use, instant download, digital only.</p><p>$4.99</p><p><a href="https://freelanceclientkit.gumroad.com/l/weekly-meal-planner-grocery-list-printable">BUY — WEEKLY MEAL PLANNER, $4.99</a></p></article>'
  _pat=re.compile(r'(<a[^>]+2027-reading-tracker-book-log-printable[^>]*>.*?</a>\s*(?:</p>\s*)?(?:</article>)?)',re.I|re.S)
  _ph,_n=_pat.subn(lambda m:m.group(1)+_card,_ph,count=1)
  if _n and 'ItemList' in _ph:
   _entry=',{"@type":"Product","name":"Weekly Meal Planner & Grocery List Printable","offers":{"@type":"Offer","price":"4.99","priceCurrency":"USD","url":"https://freelanceclientkit.gumroad.com/l/weekly-meal-planner-grocery-list-printable"}}'
   _ph=_ph.replace('}}]}</script>','}}'+_entry+']}</script>',1)
  if _n:write(_pp,_ph)
except Exception:
 pass

# v14: homepage CTA anchor may contain nested markup
try:
 _ip=S+'/index.html';_ih=read(_ip)
 if _ih and 'SHOP NEW YEAR' in _ih:
  def _cta2(m):
   a=m.group(0);a=re.sub(r'href=(["\'])[^"\']*\1',r'href=\1planners\1',a,count=1);a=a.replace('SHOP NEW YEAR &amp; EVERGREEN CARDS','SHOP PLANNERS &amp; EVERGREEN CARDS').replace('SHOP NEW YEAR & EVERGREEN CARDS','SHOP PLANNERS & EVERGREEN CARDS');return a
  _ih2=re.sub(r'<a\b[^>]*>(?:(?!</a>).){0,400}?SHOP NEW YEAR &(?:amp;)? EVERGREEN CARDS(?:(?!</a>).){0,200}?</a>',_cta2,_ih,count=1,flags=re.I|re.S)
  if _ih2!=_ih:write(_ip,_ih2)
except Exception:
 pass

# v15: homepage CTA simple targeted replace
try:
 _ip=S+'/index.html';_ih=read(_ip)
 if _ih and 'SHOP NEW YEAR' in _ih:
  _ih=_ih.replace('SHOP NEW YEAR','SHOP PLANNERS',1)
  _pre,_sep,_post=_ih.partition('SHOP PLANNERS')
  _idx=_pre.rfind('christmas-cards')
  if _idx!=-1:_pre=_pre[:_idx]+'planners'+_pre[_idx+len('christmas-cards'):]
  write(_ip,_pre+_sep+_post)
except Exception:
 pass

# v16: CTA source is title case, rendered uppercase by CSS
try:
 _ip=S+'/index.html';_ih=read(_ip)
 if _ih and 'Shop New Year &amp; Evergreen Cards' in _ih:
  _ih=_ih.replace('Shop New Year &amp; Evergreen Cards','Shop Planners &amp; Evergreen Cards',1)
  _pre,_sep,_post=_ih.partition('Shop Planners &amp; Evergreen Cards')
  _idx=_pre.rfind('christmas-cards')
  if _idx!=-1:_pre=_pre[:_idx]+'planners'+_pre[_idx+len('christmas-cards'):]
  write(_ip,_pre+_sep+_post)
except Exception:
 pass


# v17: saveable Pinterest preview images on main pages
try:
  def _svg(fn,t,s,c):
    x="<svg xmlns='http://www.w3.org/2000/svg' width='1000' height='1500'><rect width='1000' height='1500' fill='"+c+"'/><text x='500' y='620' font-family='Georgia' font-size='82' fill='#263238' text-anchor='middle'>"+t+"</text><text x='500' y='730' font-family='Arial' font-size='42' fill='#455a64' text-anchor='middle'>"+s+"</text><text x='500' y='1350' font-family='Arial' font-size='36' fill='#607d8b' text-anchor='middle'>PrintCardHub - print at home</text></svg>"
    write(S+'/'+fn,x)
  _svg('preview-planners.svg','2027 Planners','Goals, habits, money and months','#e8f5e9')
  _svg('preview-cards.svg','Printable Cards','Birthday, thank you and more','#fff3e0')
  _svg('preview-home.svg','PrintCardHub','Printable cards and planners','#e3f2fd')
  for _fn,_img,_alt in [('planners.html','preview-planners.svg','2027 printable planners preview'),('free-cards.html','preview-cards.svg','Printable greeting cards preview'),('index.html','preview-home.svg','PrintCardHub printable cards and planners preview')]:
    _p=S+'/'+_fn;_h=read(_p)
    if _h and _img not in _h and '</main>' in _h:
      write(_p,_h.replace('</main>',"<figure style='text-align:center'><img src='"+_img+"' alt='"+_alt+"' width='1000' height='1500' loading='lazy' style='max-width:420px;width:100%;height:auto'></figure></main>",1))
except Exception:
 pass
# v22 deploy retry

# v24 png replace last
try:
 for _fn in ['index.html','planners.html','cozy-coloring.html','journal-prompts.html','planner-bundle.html','ai-prompt-pack.html','plan-your-week.html']:
  _p=S+'/'+_fn;_h=read(_p)
  for _k,_v in {'Cozy+Coloring+Pages':'/pin-coloring.png','2027+Journal+Prompts':'/pin-journal.png','2027+Planner+Bundle':'/pin-bundle.png','AI+Prompt+Pack':'/pin-ai.png','Plan+Your+Week':'/pin-workbook.png'}.items(): _h=re.sub(r"https://placehold\.co/[^']*text="+re.escape(_k)+r"[^']*",_v,_h)
  _h=_h.replace('pin-coloring.svg','pin-coloring.png').replace('pin-journal.svg','pin-journal.png').replace('pin-bundle.svg','pin-bundle.png').replace('pin-ai.svg','pin-ai.png').replace('pin-workbook.svg','pin-workbook.png')
  if _h: write(_p,_h)
except Exception:
 pass

# v25 buyer wording canonical redirects
try:
 _seo=[('cozy-coloring.html','Cozy Coloring Pages to Print at Home','12 bold and easy printable coloring pages for adults. Print at home on US Letter or A4. $4.99.'),('journal-prompts.html','2027 Journal Prompts Printable','36 gentle journal prompts with lined writing space for a calmer, clearer year. $4.99.'),('planner-bundle.html','2027 Printable Planner Bundle','January planner, vision board, budget planner and habit tracker printable bundle. $9.99.'),('ai-prompt-pack.html','AI Prompt Pack for Printable Sellers','60 ChatGPT prompts for digital product ideas, Etsy and Gumroad listings, Pinterest and SEO. $7.99.'),('plan-your-week.html','Weekly Planner Workbook Printable','7-lesson plan your week workbook with exercises and a reusable weekly planner page. $6.99.')]
 for _fn,_t,_d in _seo:
  _p=S+'/'+_fn;_h=read(_p);_slug=_fn[:-5]
  _h=re.sub(r'<title>.*?</title>','<title>'+_t+' | PrintCardHub</title>',_h)
  _h=re.sub(r"<meta name='description' content='[^']*'","<meta name='description' content='"+_d+"'",_h)
  _h=re.sub(r'<h1>.*?</h1>','<h1>'+_t+'</h1>',_h)
  if 'rel=\'canonical\'' not in _h: _h=_h.replace('</head>',"<link rel='canonical' href='https://printcardhub.github.io/"+_slug+"'></head>")
  write(_p,_h)
 for _old,_new in [('coloring-pages','cozy-coloring'),('journal','journal-prompts'),('bundle','planner-bundle'),('ai-prompts','ai-prompt-pack'),('workbook','plan-your-week')]:
  write(S+'/'+_old+'.html',"<!doctype html><html><head><meta charset='utf-8'><link rel='canonical' href='https://printcardhub.github.io/"+_new+"'><meta http-equiv='refresh' content='0;url=/"+_new+"'><title>Redirecting | PrintCardHub</title></head><body><p><a href='/"+_new+"'>Continue to PrintCardHub</a></p></body></html>")
except Exception:
 pass

# v26 light animation
try:
 _css="<style data-pch='anim'>@keyframes pchfade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}body{animation:pchfade .45s ease-out}a,button{transition:transform .18s ease,box-shadow .18s ease,opacity .18s ease}a:hover,button:hover{transform:translateY(-2px)}article,.card{transition:transform .2s ease,box-shadow .2s ease}article:hover,.card:hover{transform:translateY(-4px);box-shadow:0 10px 24px rgba(0,0,0,.12)}@media(prefers-reduced-motion:reduce){body,a,button,article,.card{animation:none;transition:none}}</style>"
 for _fn in ['index.html','planners.html','free-cards.html','cozy-coloring.html','journal-prompts.html','planner-bundle.html','ai-prompt-pack.html','plan-your-week.html']:
  _p=S+'/'+_fn;_h=read(_p)
  if _h and "data-pch='anim'" not in _h: write(_p,_h.replace('</head>',_css+'</head>',1))
except Exception:
 pass

# v27 premium look
try:
 _css="<style data-pch='premium'>:root{--ink:#263238;--sage:#5f7a61;--cream:#fffaf2;--gold:#c49a3f}body{background:var(--cream);color:var(--ink);font-family:Georgia,'Times New Roman',serif}h1,h2,h3{letter-spacing:.2px;line-height:1.2}section[data-pch='new-products']{background:linear-gradient(180deg,#fffdf8,#f4efe4);border:1px solid #e7ddc8;border-radius:24px;padding:36px 24px!important;box-shadow:0 18px 40px rgba(38,50,56,.08)}section[data-pch='new-products'] h2{text-align:center;font-size:clamp(28px,4vw,40px);margin:0 0 8px}section[data-pch='new-products'] article{background:#fff;border:1px solid #eadfc9;border-radius:18px;padding:16px;box-shadow:0 8px 22px rgba(38,50,56,.07);display:flex;flex-direction:column}section[data-pch='new-products'] img{border-radius:12px;aspect-ratio:2/3;object-fit:cover}section[data-pch='new-products'] h3{font-size:20px;margin:14px 0 6px}section[data-pch='new-products'] p{font-family:Arial,sans-serif;color:#546e7a;line-height:1.5;margin:6px 0}section[data-pch='new-products'] strong{font-size:22px;color:var(--ink)}section[data-pch='new-products'] a[href*='gumroad']{display:block;text-align:center;background:var(--sage);color:#fff!important;text-decoration:none;font-family:Arial,sans-serif;font-weight:700;padding:12px 16px;border-radius:999px;margin-top:auto}section[data-pch='new-products'] a[href*='gumroad']:hover{background:#4c654e;box-shadow:0 8px 18px rgba(95,122,97,.35)}@media(max-width:640px){section[data-pch='new-products']{padding:24px 14px!important;border-radius:16px}section[data-pch='new-products'] article{padding:12px}}</style>"
 for _fn in ['index.html','planners.html']:
  _p=S+'/'+_fn;_h=read(_p)
  if _h and "data-pch='premium'" not in _h: write(_p,_h.replace('</head>',_css+'</head>',1))
except Exception:
 pass

# v28 fitness premium cards and sitemap
try:
 _p=S+'/planners.html';_h=read(_p)
 if _h and 'fitness-tracker-premium' not in _h:
  _css="<style data-pch='fitness-premium'>.pch-card{background:#fff;border:1px solid #e8ddc9;border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(38,50,56,.16);padding:0 0 20px;margin:18px 0}.pch-card h3,.pch-card p{padding-left:20px;padding-right:20px}.pch-cover{min-height:180px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:26px 20px;color:#fff;box-sizing:border-box}.pch-cover b{font-size:27px;line-height:1.18}.pch-cover span{margin-top:10px;font-size:13px;letter-spacing:.14em;text-transform:uppercase}.pch-fitness{background:linear-gradient(145deg,#123c33,#2f7d5b 55%,#c49a3f)}.pch-budget{background:linear-gradient(145deg,#243447,#58708f 55%,#c49a3f)}.pch-habit{background:linear-gradient(145deg,#4a2c5a,#8a5a9e 55%,#d9a441)}.pch-reading{background:linear-gradient(145deg,#5a2d20,#a05c3b 55%,#d9b36a)}.pch-meal{background:linear-gradient(145deg,#274e13,#6a994e 55%,#e0b458)}article img{max-width:100%;height:auto;object-fit:contain}@media(max-width:640px){.pch-cover{min-height:155px}.pch-cover b{font-size:23px}}</style>"
  _h=_h.replace('</head>',_css+'</head>',1)
  _fit="<article class='pch-card' id='fitness-tracker-premium'><div class='pch-cover pch-fitness'><b>2027 Fitness Tracker</b><span>Workout Planner Printable</span></div><h3>2027 Fitness Tracker &amp; Workout Planner Printable - 16 pages, $4.99</h3><p>Log workouts and exercises, track habits and measurements, set goals and review progress all year. Print at home or use the PDF digitally.</p><p><a href='https://freelanceclientkit.gumroad.com/l/2027-fitness-tracker-workout-planner-printable'>Get the 2027 Fitness Tracker - $4.99</a></p></article>"
  _h=re.sub(r'(<h2[^>]*>New 2027 planners</h2>)',r'\1'+_fit,_h,count=1)
  for _name,_cls,_sub in [('2027 Budget Planner','pch-budget','Budget Planner'),('2027 Habit Tracker','pch-habit','Habit Tracker'),('2027 Reading Log','pch-reading','Reading Log'),('2027 Meal Planner','pch-meal','Meal Planner')]:
   _cov="<div class='pch-cover "+_cls+"'><b>2027 "+_sub+"</b><span>Printable Planner</span></div>"
   _h=re.sub(r'(<h3[^>]*>'+re.escape(_name)+')',_cov+r'\1',_h,count=1)
  write(_p,_h)
except Exception:
 pass
try:
 _p=S+'/sitemap.xml';_h=read(_p)
 if _h:
  _h=_h.replace('<url>\n<loc>https://printcardhub.github.io/card-studio/</loc>\n<lastmod>2026-12-30</lastmod>\n</url>\n','')
  _h=re.sub(r'(<loc>https://printcardhub.github.io/planners</loc>\s*<lastmod>)[^<]+',r'\g<1>2027-01-02',_h)
  write(_p,_h)
except Exception:
 pass

# v29 premium covers correct headings
try:
 _p=S+'/planners.html';_h=read(_p)
 if _h and 'pch-cover pch-budget' not in _h:
  for _name,_cls,_sub in [('2027 Budget &amp; Bill Planner','pch-budget','Budget Planner'),('2027 Habit Tracker &amp; Goal Planner','pch-habit','Habit Tracker'),('2027 Reading Tracker','pch-reading','Reading Tracker'),('2027 Weekly Meal Planner','pch-meal','Meal Planner')]:
   _cov="<div class='pch-cover "+_cls+"'><b>2027 "+_sub+"</b><span>Printable Planner</span></div>"
   _h2=re.sub(r'(<h3[^>]*>'+re.escape(_name)+')',_cov+r'\1',_h,count=1)
   if _h2==_h:
    _h2=re.sub(r'(<h3[^>]*>'+re.escape(_name.replace('&amp;','&'))+')',_cov+r'\1',_h,count=1)
   _h=_h2
  write(_p,_h)
except Exception:
 pass

# v30 dedupe habit, meal cover, free-to-paid path
try:
 _p=S+'/planners.html';_h=read(_p)
 if _h:
  _hab="<div class='pch-cover pch-habit'><b>2027 Habit Tracker</b><span>Printable Planner</span></div>"
  _h=_h.replace(_hab+_hab,_hab)
  if 'pch-cover pch-meal' not in _h:
   _cov="<div class='pch-cover pch-meal'><b>Weekly Meal Planner</b><span>Printable Planner</span></div>"
   _h=re.sub(r'(<h3[^>]*>Weekly Meal Planner)',_cov+r'\1',_h,count=1)
  if 'free-sample-to-paid' not in _h:
   _cta="<section id='free-sample-to-paid' style='background:#123c33;color:#fff;border-radius:20px;padding:24px;margin:28px 0'><h2 style='color:#fff'>Start free, then plan the whole year</h2><p>Try the free printable cards first, then get the full 16-page 2027 Fitness Tracker &amp; Workout Planner for $4.99.</p><p><a href='/free-cards' style='color:#ffd98a;font-weight:700'>Get free printable cards</a> &nbsp; <a href='https://freelanceclientkit.gumroad.com/l/2027-fitness-tracker-workout-planner-printable' style='background:#c49a3f;color:#fff;padding:12px 18px;border-radius:999px;text-decoration:none;font-weight:700'>Buy the Fitness Tracker - $4.99</a></p></section>"
   _h=re.sub(r'(<h2[^>]*>New 2027 planners</h2>)',_cta+r'\1',_h,count=1)
  write(_p,_h)
except Exception:
 pass
# v31 budget price match
try:
 _p=S+'/planners.html';_h=read(_p)
 if _h:
  _h=_h.replace('2027 Budget &amp; Bill Planner Printable - 16 pages, $4.99','2027 Budget &amp; Bill Planner Printable - 16 pages, $5.99').replace('2027 Budget & Bill Planner Printable - 16 pages, $4.99','2027 Budget & Bill Planner Printable - 16 pages, $5.99').replace('Get the 2027 Budget Planner - $4.99','Get the 2027 Budget Planner - $5.99')
  write(_p,_h)
except Exception:
 pass
# v32 sitemap dedupe
try:
 _p=S+'/sitemap.xml';_h=read(_p)
 if _h:
  _h=re.sub(r'<url>\s*<loc>https://printcardhub.github.io/card-studio/</loc>\s*<lastmod>2026-12-30</lastmod>\s*</url>','',_h)
  write(_p,_h)
except Exception:
 pass








