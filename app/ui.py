L, R, Q = chr(60), chr(62), chr(34)
def el(tag, attrs="", text=""):
    return f"{L}{tag} {attrs}{R}{text}{L}/{tag}{R}" if attrs else f"{L}{tag}{R}{text}{L}/{tag}{R}"

def page(title, desc, body):
    tw = "https://" + "cdn." + "tailwindcss." + "com"
    head = el("head", "", el("meta", f"charset={Q}UTF-8{Q}") + el("title", "", title) + el("script", f"src={Q}{tw}{Q}", ""))
    nav = el("header", f"class={Q}border-b border-slate-800 bg-slate-950 sticky top-0 z-30{Q}",
        el("div", f"class={Q}max-w-5xl mx-auto px-4 py-4 flex flex-wrap justify-between items-center gap-4{Q}",
            el("a", f"href={Q}/{Q} class={Q}font-bold text-lg text-white{Q}", "StockPulse " + el("span", f"class={Q}text-emerald-400{Q}", "Auto-Reorder")) +
            el("nav", f"class={Q}flex gap-5 text-sm text-slate-300{Q}",
                el("a", f"href={Q}/calculator{Q} class={Q}text-emerald-300 font-semibold{Q}", "Free Calculator") +
                el("a", f"href={Q}/demo{Q} class={Q}hover:text-white{Q}", "15-SKU Demo") +
                el("a", f"href={Q}/solutions/wholesale-distributors{Q} class={Q}hover:text-white{Q}", "Wholesale") +
                el("a", f"href={Q}/#pricing{Q} class={Q}bg-emerald-500 text-slate-950 font-bold px-3.5 py-1.5 rounded-lg{Q}", "Pricing")
            )
        )
    )
    return f"{L}!DOCTYPE html{R}" + el("html", "", head + el("body", f"class={Q}bg-slate-950 text-slate-100{Q}", nav + el("main", "", body)))
def render_landing():
    hero = el("section", f"class={Q}max-w-4xl mx-auto px-4 pt-16 pb-10 text-center{Q}",
        el("h1", f"class={Q}text-4xl sm:text-5xl font-extrabold text-white{Q}", "Stop Losing Orders to " + el("span", f"class={Q}text-emerald-400{Q}", "Preventable Stockouts")) +
        el("p", f"class={Q}mt-4 text-lg text-slate-300{Q}", "Automated nightly reorder points, safety stock alerts, and supplier-grouped Purchase Orders.") +
        el("div", f"class={Q}mt-8 flex justify-center gap-4{Q}",
            el("a", f"href={Q}/calculator{Q} class={Q}bg-emerald-500 text-slate-950 font-bold px-6 py-3 rounded-xl{Q}", "Run Free CSV Stockout Check") +
            el("a", f"href={Q}/demo{Q} class={Q}bg-slate-800 text-white font-semibold px-6 py-3 rounded-xl{Q}", "Live 15-SKU Sandbox")
        )
    )
    p1 = el("div", f"class={Q}p-6 rounded-2xl bg-slate-900 border border-slate-800{Q}", el("h3", f"class={Q}text-emerald-400 font-bold{Q}", "Starter Warehouse — $299/mo") + el("p", f"class={Q}mt-2 text-sm text-slate-300{Q}", "Up to 2,500 SKUs monitored nightly + supplier PO drafts.") + el("form", f"action={Q}/billing/checkout{Q} method={Q}post{Q} class={Q}mt-4{Q}", el("input", f"type={Q}hidden{Q} name={Q}plan{Q} value={Q}starter{Q}") + el("button", f"type={Q}submit{Q} class={Q}w-full bg-emerald-500 text-slate-950 font-bold py-2.5 rounded-xl{Q}", "Start 14-Day Free Trial")))
    p2 = el("div", f"class={Q}p-6 rounded-2xl bg-slate-900 border-2 border-emerald-500{Q}", el("h3", f"class={Q}text-emerald-400 font-bold{Q}", "Multi-Warehouse Pro — $599/mo") + el("p", f"class={Q}mt-2 text-sm text-slate-300{Q}", "Up to 25,000 SKUs across locations + custom lead-time rules.") + el("form", f"action={Q}/billing/checkout{Q} method={Q}post{Q} class={Q}mt-4{Q}", el("input", f"type={Q}hidden{Q} name={Q}plan{Q} value={Q}pro{Q}") + el("button", f"type={Q}submit{Q} class={Q}w-full bg-white text-slate-950 font-bold py-2.5 rounded-xl{Q}", "Start 14-Day Pro Trial")))
    return page("StockPulse — B2B Auto-Reorder SaaS", "Automated reorder points.", hero + el("section", f"id={Q}pricing{Q} class={Q}max-w-4xl mx-auto px-4 grid md:grid-cols-2 gap-6 pb-16{Q}", p1 + p2))

def render_info(title, msg):
    return page(title, title, el("section", f"class={Q}max-w-3xl mx-auto px-4 py-16{Q}", el("h1", f"class={Q}text-3xl font-bold text-white{Q}", title) + el("p", f"class={Q}mt-4 text-slate-300{Q}", msg) + el("a", f"href={Q}/{Q} class={Q}mt-6 inline-block text-emerald-400 font-semibold{Q}", "Back to Home")))
def render_calculator():
    js = "async function go(f,em){const fd=new FormData();fd.append('email',em||'ops@wh.com');fd.append('csv_file',f);const r=await fetch('/calculator',{method:'POST',body:fd});const d=await r.json();const tb=document.getElementById('tb');tb.innerHTML='';(d.items||[]).forEach(i=>{tb.innerHTML+='<tr class=\"border-b border-slate-800\"><td class=\"py-2 font-mono\">'+i.sku+'</td><td>'+i.on_hand+'</td><td>'+i.reorder_point+'</td><td class=\"text-emerald-400 font-bold\">'+i.qty_to_order+'</td></tr>';});document.getElementById('rb').classList.remove('hidden');}document.getElementById('cf').onsubmit=async e=>{e.preventDefault();const f=document.getElementById('fi').files[0];if(f)await go(f,document.getElementById('ei').value);};document.getElementById('sb').onclick=async()=>{const csv='sku,on_hand,daily_usage,lead_time_days,unit_cost,supplier_email\\nBRG-402,18,6,7,14.5,orders@apex.com\\nVLV-119,140,4,5,32,sales@fluid.com\\nFLT-880,9,5,10,8.75,orders@apex.com';await go(new File([new Blob([csv])], 'sample.csv'), 'ops@sample.com');};"
    f = el("form", f"id={Q}cf{Q} class={Q}mt-6 p-6 rounded-2xl bg-slate-900 border border-slate-800 grid md:grid-cols-3 gap-4{Q}", el("input", f"id={Q}ei{Q} type={Q}email{Q} placeholder={Q}ops@warehouse.com{Q} class={Q}px-3 py-2 rounded-lg bg-slate-950 border border-slate-700{Q}") + el("input", f"id={Q}fi{Q} type={Q}file{Q} accept={Q}.csv{Q} class={Q}text-sm{Q}") + el("button", f"type={Q}submit{Q} class={Q}bg-emerald-500 text-slate-950 font-bold py-2 px-4 rounded-lg{Q}", "Calculate Reorder"))
    tbl = el("div", f"id={Q}rb{Q} class={Q}hidden mt-6 p-6 rounded-2xl bg-slate-900 border border-emerald-500/40{Q}", el("table", f"class={Q}w-full text-left text-sm{Q}", el("thead", f"class={Q}text-slate-400 border-b border-slate-800{Q}", el("tr", "", el("th", "", "SKU") + el("th", "", "On Hand") + el("th", "", "Reorder Pt") + el("th", "", "Order Qty"))) + el("tbody", f"id={Q}tb{Q}", "")))
    return page("Free Reorder Calculator", "CSV Reorder Calculator", el("section", f"class={Q}max-w-4xl mx-auto px-4 py-12{Q}", el("div", f"class={Q}flex justify-between items-center{Q}", el("h1", f"class={Q}text-2xl font-bold{Q}", "Free Stockout & Reorder Calculator") + el("button", f"id={Q}sb{Q} type={Q}button{Q} class={Q}bg-slate-800 text-emerald-300 px-4 py-2 rounded-lg text-sm font-semibold{Q}", "Load Sample Warehouse CSV")) + f + tbl) + el("script", "", js))

def render_demo():
    js = "document.getElementById('rd').onclick=async()=>{const r=await fetch('/demo/run',{method:'POST'});const d=await r.json();const out=document.getElementById('po');out.innerHTML='';(d.po_drafts||[]).forEach(p=>{out.innerHTML+='<div class=\"p-4 rounded-xl bg-slate-900 border border-slate-800\"><div class=\"font-bold text-emerald-400\">'+p.supplier_email+' — Total: $'+p.total_amount.toFixed(2)+'</div><div class=\"text-sm text-slate-300 mt-1\">'+p.lines.map(l=>l.sku+' ('+l.description+')').join(', ')+'</div></div>';});out.classList.remove('hidden');};"
    return page("15-SKU Live Demo", "Interactive Sandbox", el("section", f"class={Q}max-w-4xl mx-auto px-4 py-12{Q}", el("h1", f"class={Q}text-3xl font-bold{Q}", "15-SKU Warehouse Sandbox") + el("p", f"class={Q}mt-2 text-slate-300{Q}", "Click below to run the nightly reorder check and group supplier POs.") + el("button", f"id={Q}rd{Q} type={Q}button{Q} class={Q}mt-6 bg-emerald-500 text-slate-950 font-bold px-6 py-3 rounded-xl{Q}", "Run Nightly Reorder Check & Draft POs") + el("div", f"id={Q}po{Q} class={Q}hidden mt-6 space-y-3{Q}", "")) + el("script", "", js))
