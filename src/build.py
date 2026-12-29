import json, sys, pathlib

site = pathlib.Path(sys.argv[1])
langs = ["ko", "en", "ja", "zh"]
cream = json.loads((site / "data" / "cream.json").read_text(encoding="utf-8"))
data = {}
for l in langs:
    d = json.loads((site / "data" / f"{l}.json").read_text(encoding="utf-8"))
    d["cream"] = cream[l]
    data[l] = d

CSS = r"""
*{box-sizing:border-box}
body{margin:0;background:#fffdf8;color:#3d281c;font-family:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Noto Sans KR',sans-serif;-webkit-font-smoothing:antialiased}
main{width:min(100% - 48px,620px);margin:auto;padding:34px 0 24px;min-height:100svh;display:flex;flex-direction:column}
.topbar{display:flex;align-items:center;justify-content:space-between;gap:20px;padding-bottom:30px;border-bottom:1px solid #e3d8c4}
.brand{display:block;line-height:0}
.brand img{width:130px;height:auto;display:block}
.language{font:inherit;font-size:12px;letter-spacing:.02em;color:#3d281c;background:transparent;border:1px solid #d8c9b2;border-radius:3px;min-height:44px;padding:9px 28px 9px 12px;max-width:145px}
.language:focus-visible,summary:focus-visible,.tabs button:focus-visible{outline:2px solid #95724d;outline-offset:4px}
.tabs{display:flex;gap:30px;margin-top:22px;border-bottom:1px solid #d8c9b2}
.tabs button{font:inherit;font-size:15px;letter-spacing:-.015em;color:#9b8977;background:none;border:0;border-bottom:2px solid transparent;margin-bottom:-1px;padding:14px 2px 13px;cursor:pointer;-webkit-tap-highlight-color:transparent}
.tabs button[aria-selected="true"]{color:#3d281c;font-weight:600;border-bottom-color:#3d281c}
.panel[hidden]{display:none}
.group{font-size:11px;font-weight:600;letter-spacing:.1em;color:#967a52;margin:0;padding:30px 12px 12px;border-bottom:1px solid #e3d8c4}
.list{display:grid;gap:0}
details{border-bottom:1px solid #e3d8c4}
summary{display:flex;align-items:center;gap:20px;min-height:93px;padding:24px 12px;cursor:pointer;list-style:none;-webkit-tap-highlight-color:transparent;transition:background .2s}
summary::-webkit-details-marker{display:none}
summary strong{flex:1;font-size:18px;line-height:1.5;font-weight:450;letter-spacing:-.015em;overflow-wrap:anywhere}
summary:hover,details[open] summary{background:#f7f2e6}
.number{font-family:Georgia,'Times New Roman',serif;font-size:15px;letter-spacing:.06em;color:#a88b59;width:24px;flex-shrink:0}
.chevron{position:relative;width:14px;height:14px;margin:0 3px;flex-shrink:0}
.chevron:before,.chevron:after{content:'';position:absolute;background:#846a4d}
.chevron:before{width:14px;height:1px;left:0;top:6px}
.chevron:after{height:14px;width:1px;top:0;left:6px;transition:transform .2s}
details[open] .chevron:after{transform:rotate(90deg)}
.content{background:#f7f2e6;padding:16px 24px 28px 56px}
.content .product-id{font-size:13px;font-weight:600;color:#8c553f;margin:0 0 21px;line-height:1.7}
.care-section+.care-section{margin-top:20px}
.care-section h2{font-size:14px;font-weight:600;line-height:1.5;letter-spacing:-.02em;margin:0 0 9px}
.care-section.sep{border-top:1px solid #e3d8c4;padding-top:16px}
.care-section.alert h2{color:#8c553f}
.content ul,.content ol{margin:0;padding-left:18px;color:#77675c;font-size:14px;line-height:1.85}
.content ol{padding-left:20px}
.content li+li{margin-top:6px}
.content li b{font-weight:600;color:#5a4636}
.note{margin-top:22px;color:#8c7b6c;font-size:12px;line-height:1.8}
.note p{margin:0}
footer{margin-top:auto;padding-top:42px;font-size:10px;letter-spacing:.1em;color:#9b8977;line-height:1.8}
@media(max-width:380px){main{width:calc(100% - 36px);padding-top:25px}.brand img{width:112px}.topbar{gap:12px;padding-bottom:24px}.tabs{gap:22px;margin-top:16px}.tabs button{font-size:14px}summary{min-height:84px;padding:20px 7px;gap:14px}summary strong{font-size:16px}.language{max-width:120px}.content{padding-left:20px;padding-right:20px}.group{padding-left:7px}}
@media(prefers-reduced-motion:reduce){summary,.chevron:after{transition:none}}
"""

JS = r"""
const DATA=__DATA__;
const $=(s,r=document)=>r.querySelector(s);
const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!=null)n.textContent=text;return n};
const selector=$('#language');
let lang='ko',tab='cream';
function section(head,items,opts={}){
  const s=el('section','care-section'+(opts.sep?' sep':'')+(opts.alert?' alert':''));
  s.append(el('h2',null,head));
  const list=el(opts.ordered?'ol':'ul');
  items.forEach(v=>{const li=el('li');if(Array.isArray(v)){li.append(el('b',null,v[0]));li.append(document.createTextNode(' — '+v[1]))}else li.textContent=v;list.append(li)});
  s.append(list);return s;
}
function entry(n,title,id,build){
  const d=el('details');if(id)d.id=id;
  const sum=el('summary');
  const num=el('span','number',String(n).padStart(2,'0'));num.setAttribute('aria-hidden','true');
  const chev=el('span','chevron');chev.setAttribute('aria-hidden','true');
  sum.append(num,el('strong',null,title),chev);
  const box=el('div','content');build(box);
  d.append(sum,box);return d;
}
function careEntry(n,item,id,heads){
  return entry(n,item.t,id,box=>{
    box.append(el('p','product-id',item.for));
    if(item.steps&&item.steps.length)box.append(section(heads[0],item.steps,{ordered:true}));
    if(item.extras&&item.extras.length)box.append(section(heads[1],item.extras));
    if(item.call&&item.call.length)box.append(section(heads[2],item.call,{sep:true,alert:true}));
    const em=[item.after,item.sos].filter(Boolean);
    if(em.length)box.append(section(heads[3],em,{sep:true,alert:true}));
  });
}
function render(){
  const t=DATA[lang],ui=t.ui;
  const open=new Set([...document.querySelectorAll('details[open]')].map(d=>d.id));
  document.documentElement.lang=lang==='zh'?'zh-Hans':lang;
  selector.value=lang;selector.setAttribute('aria-label',ui.language);
  document.querySelectorAll('.tabs button').forEach((b,i)=>{b.textContent=ui.tabs[i];b.setAttribute('aria-selected',String(b.dataset.tab===tab))});
  const cream=$('#panel-cream'),care=$('#panel-care');
  cream.hidden=tab!=='cream';care.hidden=tab!=='care';
  const cl=el('section','list');cl.setAttribute('aria-label',ui.tabs[0]);
  t.cream.products.forEach((p,i)=>cl.append(entry(i+1,t.cream.names[i],'cream-'+(i+1),box=>{
    box.append(el('p','product-id',p[0]));
    t.cream.heads.forEach((h,j)=>box.append(section(h,p[1][j],{sep:j>=t.cream.heads.length-2})));
  })));
  const cn=el('aside','note');cn.append(el('p',null,ui.creamNote));
  cream.replaceChildren(cl,cn);
  const g1=el('h2','group',ui.groups[0]),l1=el('section','list');l1.setAttribute('aria-label',ui.groups[0]);
  t.summary.forEach((it,i)=>l1.append(careEntry(i+1,it,'quick-'+(i+1),ui.heads)));
  const g2=el('h2','group',ui.groups[1]),l2=el('section','list');l2.setAttribute('aria-label',ui.groups[1]);
  t.detail.forEach((it,i)=>l2.append(careEntry(i+1,it,'care-'+(i+1),ui.heads)));
  const an=el('aside','note');an.append(el('p',null,ui.careNote));
  care.replaceChildren(g1,l1,g2,l2,an);
  open.forEach(id=>{const d=id&&document.getElementById(id);if(d)d.open=true});
  const idx=tab==='cream'?0:1;
  document.title=ui.tabs[idx]+' | AP865 CLINIC';
  $('meta[name="description"]').content=ui.tabs.join(' · ');
  $('footer').textContent=ui.footer[idx];
}
function setTab(next,push){tab=next==='care'?'care':'cream';if(push){try{history.replaceState(null,'',tab==='care'?'#care':location.pathname+location.search)}catch{}}render()}
selector.addEventListener('change',()=>{lang=selector.value;try{localStorage.setItem('howtouse-language',lang)}catch{}render()});
document.querySelectorAll('.tabs button').forEach(b=>b.addEventListener('click',()=>setTab(b.dataset.tab,true)));
function fromHash(){const h=location.hash.replace('#','');if(h==='care'||h==='aftercare'||h.startsWith('care-')||h.startsWith('quick-'))return 'care';return 'cream'}
window.addEventListener('hashchange',()=>setTab(fromHash(),false));
try{const q=new URLSearchParams(location.search).get('lang');const saved=localStorage.getItem('howtouse-language');if(q&&Object.hasOwn(DATA,q))lang=q;else if(Object.hasOwn(DATA,saved))lang=saved}catch{}
tab=fromHash();render();
if(location.hash.length>1){const d=document.getElementById(location.hash.slice(1));if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView()}}
"""

HTML = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#fffdf8">
<meta name="description" content="크림 사용 안내 · 시술 후 주의사항">
<meta name="robots" content="noindex">
<title>크림 사용 안내 | AP865 CLINIC</title>
<link rel="icon" href="assets/ap865-logo.svg">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>__CSS__</style>
</head>
<body>
<main>
<div class="topbar"><a class="brand" href="https://ap865.com/" aria-label="AP865 CLINIC"><img src="assets/ap865-logo.svg" alt="AP865 CLINIC" width="130" height="56"></a><select class="language" id="language" aria-label="언어 선택"><option value="ko" lang="ko">한국어</option><option value="en" lang="en">English</option><option value="ja" lang="ja">日本語</option><option value="zh" lang="zh">中文</option></select></div>
<nav class="tabs" role="tablist"><button type="button" role="tab" data-tab="cream" aria-controls="panel-cream" aria-selected="true">크림 사용 안내</button><button type="button" role="tab" data-tab="care" aria-controls="panel-care" aria-selected="false">시술 후 주의사항</button></nav>
<div class="panel" id="panel-cream" role="tabpanel"></div>
<div class="panel" id="panel-care" role="tabpanel" hidden></div>
<footer>HOW TO USE · 크림 사용 안내</footer>
</main>
<script>__JS__</script>
</body>
</html>
"""

payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
out = HTML.replace("__CSS__", CSS.strip()).replace("__JS__", JS.strip().replace("__DATA__", payload))
(site / "index.html").write_text(out, encoding="utf-8")
print("index.html", len(out.encode("utf-8")), "bytes")
