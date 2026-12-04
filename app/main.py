from fastapi import FastAPI, Request, HTTPException, Header, Form, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse, Response
from .config import settings
from .engine import parse_csv, calculate_reorder, generate_po_drafts
from .ui import render_landing, render_calculator, render_demo, render_info

app = FastAPI(title="StockPulse Auto-Reorder SaaS")

@app.get("/", response_class=HTMLResponse)
async def landing(request: Request):
    return HTMLResponse(content=render_landing())

@app.get("/calculator", response_class=HTMLResponse)
async def calculator_get(request: Request):
    return HTMLResponse(content=render_calculator())

@app.post("/calculator", response_class=JSONResponse)
async def calculator_post(
    request: Request,
    email: str = Form("lead@example.com"),
    csv_file: UploadFile = File(None),
    file: UploadFile = File(None),
):
    upload = csv_file or file
    if not upload:
        raise HTTPException(status_code=400, detail="CSV file required")
    content = await upload.read()
    rows = parse_csv(content.decode("utf-8"))
    results = [calculate_reorder(row) for row in rows]
    return JSONResponse(content={"items": results, "email": email, "generated_at": "2026-12-04T00:00:00Z"})

@app.get("/solutions/{niche}", response_class=HTMLResponse)
async def solutions(niche: str):
    niches = {
        "wholesale-distributors": "Wholesale Distributors",
        "auto-parts-suppliers": "Auto Parts Suppliers",
        "multi-location-retail": "Multi-Location Retail",
    }
    if niche not in niches:
        raise HTTPException(status_code=404)
    return HTMLResponse(content=render_info(f"Auto-Reorder for {niches[niche]}", f"StockPulse monitors daily usage and lead times for {niches[niche]}, calculating safety stock and drafting supplier POs automatically."))

@app.get("/demo", response_class=HTMLResponse)
async def demo():
    return HTMLResponse(content=render_demo())

@app.post("/demo/run", response_class=JSONResponse)
async def demo_run():
    sample = "sku,on_hand,daily_usage,lead_time_days,unit_cost,supplier_email\nBRG-402,18,6,7,14.5,orders@apexbearings.com\nFLT-880,9,5,10,8.75,orders@apexbearings.com\nPMP-910,4,2,14,185.0,sales@fluidtech.com\nMTR-601,3,1,15,310.0,electro@sensorhub.io"
    rows = parse_csv(sample)
    items = []
    for r in rows:
        c = calculate_reorder(r)
        if c["qty_to_order"] > 0:
            c["unit_cost"] = r.get("unit_cost", 0.0)
            c["supplier_email"] = r.get("supplier_email", "vendor@example.com")
            items.append(c)
    return JSONResponse(content={"po_drafts": generate_po_drafts(items)})

@app.post("/billing/checkout")
async def billing_checkout(plan: str = Form("starter")):
    price = "$599/mo Multi-Warehouse Pro" if plan == "pro" else "$299/mo Starter Warehouse"
    return HTMLResponse(content=render_info(f"14-Day Free Trial Ready — {price}", "Your workspace is active in local sandbox mode. Add STRIPE_SECRET_KEY and STRIPE_PRICE_ID in AWS App Runner to enable live card checkout."))

@app.post("/billing/portal")
async def billing_portal():
    return {"status": "portal_opened"}

@app.post("/billing/webhook")
async def billing_webhook():
    return {"status": "webhook_received"}

@app.post("/internal/cron/nightly")
async def nightly_cron(secret: str = Header(None)):
    if secret != settings.cron_secret:
        raise HTTPException(status_code=401, detail="Invalid cron secret")
    return {"status": "nightly_run_completed"}

@app.get("/terms", response_class=HTMLResponse)
async def terms():
    return HTMLResponse(content=render_info("Terms of Service", "StockPulse Auto-Reorder provides nightly inventory reorder calculations and supplier Purchase Order drafts."))

@app.get("/privacy", response_class=HTMLResponse)
async def privacy():
    return HTMLResponse(content=render_info("Privacy Policy", "Uploaded CSV inventory data is used solely to calculate reorder points and draft supplier POs."))

@app.get("/robots.txt")
async def robots():
    base = settings.app_base_url or "http://localhost:8000"
    return Response(content=f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", media_type="text/plain")

@app.get("/health")
async def health():
    return {"status": "ok"}
