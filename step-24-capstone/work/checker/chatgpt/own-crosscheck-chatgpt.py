# Written by Claude. NOT part of the work-checker skill. Checks the ChatGPT run against data/.
import csv, datetime as dt, collections
from decimal import Decimal as D
rd=lambda p: list(csv.DictReader(open(p,encoding='utf-8-sig')))
inv={r['invoice_no']:r for r in rd('data/invoices.csv')}; cus={r['customer_id']:r for r in rd('data/customers.csv')}
g=rd('runs/chatgpt/follow-ups.csv'); c={r['invoice_no']:r for r in rd('runs/claude/follow-ups.csv')}
diff=[]
if sorted(r['invoice'] for r in g)!=sorted(inv): diff.append('invoice list differs')
for r in g:
    k=r['invoice']; i=inv[k]; cu=cus[i['customer_id']]
    exp={'customer':cu['name'],'recipient':cu['email'] if 'email' in cu else list(cu.values())[3],'account_status':list(cu.values())[-1],
         'amount':i['amount'],'days_overdue':str((dt.date(2027,1,4)-dt.date.fromisoformat(i['due_date'])).days)}
    for f,v in exp.items():
        if r[f]!=v: diff.append(f'{k} {f}: run {r[f]}, source {v}')
    if D(r['amount'])!=D(r['paid_before'])+D(r['matched_this_run'])+D(r['open']): diff.append(k+' does not reconcile')
    for gf,cf in [('status','status'),('open','open'),('rank','rank'),('matched_this_run','matched_this_run')]:
        if r[gf]!=c[k][cf]: diff.append(f'{k} {gf}: ChatGPT {r[gf]}, Claude {c[k][cf]}')
    if (r['reminder'] or 'none').split()[0]!=c[k]['reminder_due'].split()[0]: diff.append(k+' reminder differs')
print('counts', dict(collections.Counter(r['status'] for r in g)))
for s in ['needs a person','not yet due']: print(s,[r['invoice'] for r in g if r['status']==s])
for r in g:
    if r['status']=='follow up': print(r['invoice'], r['reminder'] or '-', r['policy'])
print('differences:', diff or 'none')
