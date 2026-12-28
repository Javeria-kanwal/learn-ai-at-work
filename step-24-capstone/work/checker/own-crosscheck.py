# Written by Claude (who also did the run). NOT part of the work-checker skill. Rebuilds results from data/ only.
import csv, datetime as dt
from decimal import Decimal as D
def rd(n): return list(csv.DictReader(open('data/'+n+'.csv', encoding='utf-8-sig')))
inv, pay, cus, dis = map(rd, ['invoices','payments','customers','disputes'])
run = {r['invoice_no']: r for r in csv.DictReader(open('runs/claude/follow-ups.csv', encoding='utf-8'))}
asof = dt.date(2027,1,4); names = {c['customer_id']: c['name'] for c in cus}
disputed = {d['invoice_no'] for d in dis if d['status']=='open'}
opn = {i['invoice_no']: D(i['amount'])-D(i['amount_paid']) for i in inv}
matched = {k: D(0) for k in opn}; held = set()
for p in pay:
    ids = [c for c,n in names.items() if n==p['payer_name']] or [c for c,n in names.items() if n.startswith(p['payer_name'])]
    ref = [i for i in inv if i['invoice_no']==p['reference'] and i['customer_id'] in ids]
    if len(ids)==1 and ref and D(p['amount'])<=opn[p['reference']]:
        matched[p['reference']] += D(p['amount']); print('match', p['payment_id'], p['reference'])
    else:
        held |= set(ids); print('person', p['payment_id'], p['amount'], ids)
diffs = []; rank = []
for i in inv:
    k=i['invoice_no']; o=opn[k]-matched[k]
    due=dt.date.fromisoformat(i['due_date']); days=(asof-due).days
    if dt.date.fromisoformat(i['invoice_date'])+dt.timedelta(30)!=due: diffs.append(k+' due date is not invoice date + 30')
    stage={'none':('friendly reminder',5),'friendly':('second reminder',15),'second':('final notice',30),'final':None}[i['reminder_stage_sent']]
    st = 'paid' if o==0 else 'disputed' if k in disputed else 'needs a person' if i['customer_id'] in held else 'not yet due' if days<=0 else 'follow up'
    rem = stage[0] if st=='follow up' and stage and days>=stage[1] else 'none'
    if st=='follow up': rank.append((-days,-o,k))
    if o==D(i['amount']) and days>=45 and k not in disputed: print('hold threshold', k, days)
    r=run[k]
    for f,v in [('status',st),('reminder_due',rem),('open',o),('days_overdue',days),('matched_this_run',matched[k]),('customer_name',names[i['customer_id']])]:
        got = D(r[f]) if isinstance(v,D) else int(r[f]) if isinstance(v,int) else r[f]
        if got!=v: diffs.append(f'{k} {f}: run {got}, rebuilt {v}')
    if D(r['amount'])!=D(r['paid_before'])+D(r['matched_this_run'])+D(r['open']): diffs.append(k+' row does not reconcile')
    if st!='paid' and days>0: print('row', k, st, days, o, 'reminder:', rem)
    if i['amount_paid']!='0.00': diffs.append(k+' has paid_before')
order=[k for *_,k in sorted(rank)]
runorder=[k for k,r in sorted(run.items(), key=lambda x:int(x[1]['rank'] or 99)) if r['rank']]
if order!=runorder: diffs.append(f'ranking differs: {order} vs {runorder}')
print('order', order)
by={}
for r in run.values(): by[r['status']]=by.get(r['status'],0)+D(r['open'])
print('by status', {k:str(v) for k,v in by.items()}, 'sum', sum(by.values()))
print('differences:', diffs or 'none')
