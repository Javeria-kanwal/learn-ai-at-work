"""Draft Copperleaf's month-end receivables report.

Draft only: this script reads five input files and writes october-report.md
next to itself. It sends, pays, deletes and contacts nobody.

Usage:  python build_report.py 2026-10-31
Rules:  step-09-month-end-setup/work/month-end/instructions.md
"""
import csv
import re
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal as D, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # repo root, so the paths below work from any folder
POLICY = "copperleaf/policies/credit-and-collections-policy.md"
CSVS = {
    "invoices": ("copperleaf/invoices.csv",
                 {"invoice_no", "customer_id", "due_date", "amount", "amount_paid", "status"}),
    "payments": ("copperleaf/payments-week-44.csv",
                 {"payment_id", "date_received", "payer_name", "amount", "reference"}),
    "customers": ("copperleaf/customers.csv", {"customer_id", "name", "credit_limit"}),
    "corrections": ("step-09-month-end-setup/work/month-end/corrections.csv",
                    {"payment_id", "invoice_no", "amount", "confirmed_by", "date", "note"}),
}
BANDS = ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]


def fail(msg):
    # The instructions say to stop and tell the person, never to guess past a problem.
    sys.exit(f"STOP: {msg}")


def money(text):
    try:
        return D(text)
    except InvalidOperation:
        fail(f"'{text}' is not an amount")


def day(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        fail(f"'{text}' is not a date in YYYY-MM-DD form")


def m(x):
    return f"{x:,.2f}"


def load(key):
    rel, needed = CSVS[key]
    path = ROOT / rel
    if not path.is_file():
        fail(f"missing input file {rel}")
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = needed - set(reader.fieldnames or [])
        if missing:
            fail(f"{rel} lacks the columns {sorted(missing)}")
        return [{k: (v or "").strip() for k, v in row.items()} for row in reader]


def band(days):
    if days <= 0:
        return BANDS[0]  # due today still counts as not yet overdue
    if days <= 30:
        return BANDS[1]
    if days <= 60:
        return BANDS[2]
    return BANDS[3] if days <= 90 else BANDS[4]


def section(title, headers, rows, empty="None."):
    out = ["", f"## {title}", ""]
    if not rows:
        return out + [empty]
    out += ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    return out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]


def main():
    if len(sys.argv) != 2:
        fail("give the run date: python build_report.py YYYY-MM-DD")
    # No default date: an aging run on "today" by accident would give wrong bands.
    run_date = day(sys.argv[1])

    policy_path = ROOT / POLICY
    if not policy_path.is_file():
        fail(f"missing input file {POLICY}")
    found = re.search(r"\|\s*Version\s*\|\s*([\d.]+)\s*\|", policy_path.read_text(encoding="utf-8"))
    if not found:
        fail("cannot read the version from the policy's own table")
    version = found.group(1)

    customers = {r["customer_id"]: {"name": r["name"], "limit": money(r["credit_limit"])}
                 for r in load("customers")}
    id_by_name = {c["name"]: cid for cid, c in customers.items()}

    invoices = {}
    for r in load("invoices"):
        if r["status"] not in ("Paid", "Open", "Disputed"):
            fail(f"{r['invoice_no']} has an unknown status '{r['status']}'")
        if r["customer_id"] not in customers:
            fail(f"{r['invoice_no']} belongs to unknown customer {r['customer_id']}")
        invoices[r["invoice_no"]] = {
            "customer": r["customer_id"], "due": day(r["due_date"]), "status": r["status"],
            "balance": money(r["amount"]) - money(r["amount_paid"]),
        }

    # Oldest first, so when a payment is repeated the first one is applied and the
    # duplicate is held rather than overpaying the invoice.
    payments = sorted(load("payments"), key=lambda p: (p["date_received"], p["payment_id"]))
    by_id = {p["payment_id"]: p for p in payments}
    left = {p["payment_id"]: money(p["amount"]) for p in payments}
    applied = []

    def is_open(no):
        inv = invoices.get(no)
        return inv is not None and inv["status"] != "Paid" and inv["balance"] > 0

    def apply(pid, no, amount):
        invoices[no]["balance"] -= amount
        left[pid] -= amount
        applied.append(amount)

    def why_not(p):
        # Policy 8.1: all of payer, reference and amount must match one open invoice.
        refs = p["reference"].split()
        if len(refs) != 1:
            return "reference is not a single invoice number"
        no = refs[0]
        if no not in invoices:
            return f"reference {no} is not an invoice"
        if not is_open(no):
            return f"{no} is not open (already paid or settled)"
        if invoices[no]["customer"] != id_by_name.get(p["payer_name"]):
            return f"payer is not the customer on {no}"
        if money(p["amount"]) != invoices[no]["balance"]:
            return f"amount differs from the open balance on {no}"
        return None

    # Corrections go first: Rosa's confirmed amounts must not be taken by a looser match.
    corrected = set()
    for r in load("corrections"):
        pid, no, amount = r["payment_id"], r["invoice_no"], money(r["amount"])
        if pid not in by_id or not is_open(no):
            fail(f"correction {pid} / {no} does not match a payment and an open invoice")
        if amount > left[pid] or amount > invoices[no]["balance"]:
            fail(f"correction {pid} / {no} is larger than the payment or the invoice balance")
        apply(pid, no, amount)
        corrected.add(pid)

    for p in payments:
        if p["payment_id"] not in corrected and why_not(p) is None:
            apply(p["payment_id"], p["reference"], money(p["amount"]))

    unallocated = []
    for p in payments:
        pid = p["payment_id"]
        if left[pid] > 0:
            reason = ("left over after the confirmed allocation" if pid in corrected
                      else why_not(p) or "no exact match")
            unallocated.append((pid, p["payer_name"], p["reference"], left[pid], reason))
    received = sum(money(p["amount"]) for p in payments)
    unalloc_total = sum(u[3] for u in unallocated)
    if received != sum(applied) + unalloc_total:
        fail("payments received do not equal applied plus unallocated")

    # Age from the due date, after payments, so settled invoices never reach the bands.
    open_rows = [(no, inv["customer"], (run_date - inv["due"]).days, inv["balance"], inv["status"])
                 for no, inv in invoices.items() if is_open(no)]
    band_total = {b: D(0) for b in BANDS}
    disputed = []
    for no, cid, days, bal, status in open_rows:
        if status == "Disputed":
            disputed.append((no, customers[cid]["name"], days, m(bal), bal))  # kept out of the bands
        else:
            band_total[band(days)] += bal
    total_open = sum(r[3] for r in open_rows)
    disputed_total = sum(d[4] for d in disputed)
    if sum(band_total.values()) + disputed_total != total_open:
        fail("band totals plus disputed do not add up to total open")

    # A customer's balance is everything owed, due or not (policy Appendix B),
    # and a disputed invoice is still owed, so it counts here.
    rows_by_cust = defaultdict(list)
    for row in open_rows:
        rows_by_cust[row[1]].append(row)
    balance = {cid: sum(r[3] for r in rows) for cid, rows in rows_by_cust.items()}

    top5 = sorted(balance, key=lambda c: (-balance[c], customers[c]["name"]))[:5]
    top5_rows = []
    for cid in top5:
        limit = customers[cid]["limit"]
        pct = f"{balance[cid] / limit * 100:.1f}%" if limit else "n/a"
        top5_rows.append((customers[cid]["name"], m(balance[cid]), m(limit), pct))

    # Policy 4.1 says "any invoice", so a disputed invoice counts towards the 60-day test.
    holds = []
    for cid, rows in rows_by_cust.items():
        limit, reasons = customers[cid]["limit"], []
        oldest = max(rows, key=lambda r: r[2])
        if oldest[2] > 60:
            reasons.append(f"{oldest[0]} is {oldest[2]} days overdue")
        if balance[cid] > limit * D("1.10"):
            reasons.append(f"balance {m(balance[cid])} is more than 10% over the {m(limit)} limit")
        if reasons:
            holds.append((customers[cid]["name"], "; ".join(reasons)))

    # 45 days is the final-notice stage; at more than 60 the account is on hold instead.
    # Disputed invoices are left out because policy 5.2 stops reminders on them.
    notices = sorted((r for r in open_rows if r[4] != "Disputed" and 45 <= r[2] <= 60),
                     key=lambda r: -r[2])

    lines = [
        "# Copperleaf Supply: month-end receivables report (DRAFT)",
        "",
        f"- Run date: {run_date.isoformat()}",
        f"- Policy version: {version} ({POLICY})",
        "- Inputs used:",
        *[f"  - {rel}" for rel, _ in CSVS.values()],
        f"  - {POLICY}",
        "- Draft only: nothing has been sent, paid, changed or deleted.",
        "",
        f"## Total open: {m(total_open)}",
        "",
        "Includes disputed invoices. Bands plus disputed equal this total.",
    ]
    lines += section("Open balance by age band (days overdue at the run date)",
                     ["Band", "Open balance"], [(b, m(band_total[b])) for b in BANDS])
    lines += section(f"Disputed invoices, kept out of the bands (total {m(disputed_total)})",
                     ["Invoice", "Customer", "Days overdue", "Balance"], [d[:4] for d in disputed])
    lines += section(f"Unallocated payments (total {m(unalloc_total)})",
                     ["Payment", "Payer", "Reference", "Amount held", "Why held"],
                     [(u[0], u[1], u[2], m(u[3]), u[4]) for u in unallocated])
    lines += ["", f"Payments received {m(received)} = applied {m(sum(applied))} "
                  f"+ unallocated {m(unalloc_total)}. Unallocated money is not netted against invoices."]
    lines += section("Five largest balances against credit limits",
                     ["Customer", "Balance", "Credit limit", "Balance as % of limit"], top5_rows)
    lines += section("Accounts that meet the hold rule (policy 4.1)", ["Customer", "Why"], holds)
    lines += ["", "These are proposals for the Finance Manager to approve (policy 4.3). "
                  "No account has been placed on hold."]
    lines += section("Invoices at the 45-day final-notice stage (policy 5.1)",
                     ["Invoice", "Customer", "Days overdue", "Balance"],
                     [(r[0], customers[r[1]]["name"], r[2], m(r[3])) for r in notices])
    lines += ["", "Final notices are signed and sent by the Finance Manager. None has been drafted or sent."]

    (HERE / "october-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {HERE / 'october-report.md'}")


main()
