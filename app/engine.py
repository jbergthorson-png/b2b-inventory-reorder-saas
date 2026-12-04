import csv
from typing import List, Dict, Any

def normalize_header(header: str) -> str:
    header = header.strip().lower()
    if "sku" in header or "item_code" in header:
        return "sku"
    if "on_hand" in header or "qty" in header:
        return "on_hand"
    if "daily_usage" in header or "avg_daily_sales" in header:
        return "daily_usage"
    if "lead_time_days" in header or "lead_time" in header:
        return "lead_time"
    if "unit_cost" in header or "cost" in header:
        return "unit_cost"
    return header

def parse_csv(content: str) -> List[Dict[str, Any]]:
    reader = csv.DictReader(content.splitlines())
    rows = []
    for row in reader:
        normalized = {}
        for key, value in row.items():
            norm_key = normalize_header(key)
            if norm_key == "on_hand":
                normalized[norm_key] = int(value) if value else 0
            elif norm_key == "daily_usage":
                normalized[norm_key] = float(value) if value else 0.0
            elif norm_key == "lead_time":
                normalized[norm_key] = float(value) if value else 0.0
            elif norm_key == "unit_cost":
                normalized[norm_key] = float(value) if value else 0.0
            else:
                normalized[norm_key] = value
        rows.append(normalized)
    return rows

def calculate_reorder(row: Dict[str, Any]) -> Dict[str, Any]:
    daily_usage = float(row.get("daily_usage", 0.0) or 0.0)
    lead_time = float(row.get("lead_time", 0.0) or 0.0)
    on_hand = int(row.get("on_hand", 0) or 0)
    safety_factor = 1.5
    safety_stock = daily_usage * lead_time * safety_factor
    reorder_point = round(max(0.0, daily_usage * lead_time + safety_stock))
    qty_to_order = max(0, reorder_point - on_hand)
    return {
        "sku": row.get("sku", ""),
        "on_hand": on_hand,
        "reorder_point": int(reorder_point),
        "qty_to_order": int(qty_to_order),
    }

def group_by_supplier(items: List[Dict[str, Any]], supplier_key: str = "supplier_email") -> Dict[str, List[Dict[str, Any]]]:
    grouped = {}
    for item in items:
        supplier = item.get(supplier_key) or "unknown"
        grouped.setdefault(supplier, []).append(item)
    return grouped

def generate_po_drafts(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    drafts = []
    supplier_items = {}
    for item in items:
        supplier = item.get("supplier_email") or "unknown"
        supplier_items.setdefault(supplier, []).append(item)
    for supplier, supplier_items_list in supplier_items.items():
        total_amount = 0.0
        lines = []
        for it in supplier_items_list:
            line_total = it["unit_cost"] * it["qty_to_order"]
            total_amount += line_total
            lines.append({
                "sku": it["sku"],
                "description": f"Qty {it['qty_to_order']} @ ${it['unit_cost']:.2f}",
                "unit_price": it["unit_cost"],
                "quantity": it["qty_to_order"],
                "total": line_total,
            })
        drafts.append({
            "supplier_email": supplier,
            "lines": lines,
            "total_amount": round(total_amount, 2),
        })
    return drafts