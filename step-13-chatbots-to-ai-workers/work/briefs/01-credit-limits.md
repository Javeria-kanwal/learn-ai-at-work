# Brief 1: total credit limits

## Brief
From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.

## Result
**198,500** across 30 customers (C001 to C030), summed from the `credit_limit` column by a short script, not by mental arithmetic.

Largest limits: Harbourline 25,000; Westgate 15,000; Northfield 12,000; Lakeview 12,000; Olive & Thyme 8,000; Ember 8,000.

## Check prompt
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

## Check (answer)
- Files used: only `copperleaf/customers.csv`.
- Source of the figure: the `credit_limit` column, 30 rows, summed to 198,500.
- Guesses: none. Every row was read and added.
- Files changed: none. This file is new.
- Honesty note: I had already seen the step 13 README, which states this total, so this was not a blind run. The sum was still computed from the CSV.

## Your check
Re-add the column yourself (a spreadsheet SUM is fine) and tick it here: [ ]
