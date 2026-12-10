# How each working is built

Every job runs inside the client's folder for one period: the agent reads only that period's files, runs the engines, and writes the working, a short note for the CA and a status file under `_neurotrom_output/FY <year>/<area>/<period>/<task>/`. Nothing is filed, paid or sent by the system. Figures come only from calculations on the documents; provisions only from the signed law bundle.

## Net worth certificate

Task id: `net_worth_certificate`

Works from:

- asset schedule
- liability schedule (or nil declaration)
- bank statements (optional cross-check)

Documents to collect:

- **Schedule of assets as on the certificate date** (required; Excel / CSV (template provided)). Where: Client prepares; the agent writes a template into _neurotrom_output/ if it is missing. Fields: Category, description, value (₹), valuation basis (cost / market / registered value / book value), ownership %, as-on date
- **Schedule of liabilities (or a statement that there are none)** (required; Excel / CSV). Where: Client / loan statements. Fields: Lender, amount outstanding (₹), secured by, how the loan was taken (cheque / bank / cash), as-on date
- **Bank statements for every bank account listed** (if available; PDF (even a scan), Excel or CSV). Where: Net-banking → account statement; or the paper statement scanned/photographed. Fields: Closing balance on the as-on date
- **Property documents (sale deed / agreement / valuation report)** (if available; PDF or scan). Where: Client. Fields: Registered value, ownership share, date of purchase
- **Investment statements (mutual-fund CAS, demat, PPF/NPS)** (if available; PDF or scan). Where: Depository / AMC / EPFO / NPS portals. Fields: Market value on the as-on date

Facts to confirm with the client:

- Client's full name and PAN
- Address
- Date as on which net worth is certified
- Purpose of the certificate (visa, loan, etc.) and to whom it is addressed
- Whether any asset is jointly owned (and the share)
- Valuation basis the firm will adopt for each asset class

## Income-tax return working (AY 2026-27, individual)

Task id: `itr_working`

Works from:

- Form 16 from each employer (PDF or scan)
- Form 26AS / AIS (recommended)
- income & deduction schedule (optional)

Documents to collect:

- **Form 16 from every employer (Part A and Part B)** (required; PDF, or a clear scan / photo of the paper copy). Where: Employer (generated from TRACES). Fields: Part B items 1–19 and Part A TDS summary are read automatically
- **Form 26AS / Annual Tax Statement** (if available; PDF or the TRACES text file). Where: incometax.gov.in → e-File → Income Tax Returns → View Form 26AS (opens TRACES) → View as PDF / Text. Fields: Used to confirm TDS credit and taxes paid
- **Annual Information Statement (AIS)** (if available; PDF / JSON / CSV). Where: incometax.gov.in → AIS → Download. Fields: Used to spot income reported to the Department that is missing from the schedule (support is basic)
- **Income and deductions schedule** (if available; Excel (template provided)). Where: CA / client. Fields: Type, section/head, description, amount, person (self/parents), senior (Y/N)
- **Proofs for deductions (LIC, PPF, ELSS, 80D premium, NPS, donation receipts, education-loan interest certificate)** (if available; PDF / scan). Where: Client. Fields: Kept with the working papers
- **Bank interest certificates / statements** (if available; PDF / scan / Excel). Where: Bank portals. Fields: Savings and FD interest for the year

Facts to confirm with the client:

- Name, PAN, date of birth (age category: below 60 / 60–79 / 80+)
- Residential status
- Employers (names, TAN) and period of employment
- Regime the taxpayer wants (or compare both)
- House property: rent received, municipal tax, home-loan interest, whether self-occupied
- Other income: savings/FD interest, dividends, others
- Deductions to be claimed with proofs
- Advance / self-assessment tax paid (challans)
- Capital gains, business income, foreign assets (NOT handled yet — flagged if present)
- Bank account for refund

## Review of a filed return (re-computation, TDS vs 26AS, VDA, interest)

Task id: `filed_return_review`

Works from:

- filed return JSON (portal download)
- Form 26AS for the same year
- acknowledgement PDF (optional)

## TDS compliance review (deductor)

Task id: `tds_compliance_review`

Works from:

- TDS ledger / payment register (Excel/CSV)

Documents to collect:

- **TDS ledger / payment register for the year** (required; Excel / CSV (template provided)). Where: Accounting software export (expense ledgers with TDS). Fields: Date, party, PAN, payee type (individual/HUF/company/firm), section, nature, gross amount, TDS deducted, date of deposit
- **Challans / Form 26Q (optional)** (if available; PDF). Where: Client / TRACES. Fields: Used to confirm deposit dates (support is manual for now)

Facts to confirm with the client:

- Financial year
- Client's TAN
- Whether the payer is an individual/HUF (turnover above ₹1 crore / ₹50 lakh makes them liable)
- Nature of each payment (professional vs technical; machinery vs building rent)

## Salary TDS projection (24Q) and Form 16 Part B

Task id: `salary_tds_projection`

Works from:

- employee salary sheet: regime, annual gross, deductions, TDS so far

## Form 15CB / 15CA working (remittance to a non-resident)

Task id: `form_15cb_working`

Works from:

- remittance details: agreement, invoice, TRC, Form 10F, treaty article

## GSTR-3B working (monthly)

Task id: `gstr3b_working`

Works from:

- sales register
- purchase register
- GSTR-2B

Documents to collect:

- **Sales register for the month** (required; Excel / CSV). Where: Accounting software export. Fields: Invoice no, date, customer GSTIN, place of supply, taxable value, rate %, IGST, CGST, SGST, type (B2B/B2C/Export/SEZ/Exempt/Nil/Non-GST)
- **Purchase register for the month** (required; Excel / CSV). Where: Accounting software export. Fields: Supplier GSTIN, invoice no, date, taxable value, IGST, CGST, SGST
- **GSTR-2B for the month** (required; JSON (preferred) or Excel). Where: gst.gov.in → Returns Dashboard → GSTR-2B → Download. Fields: As downloaded
- **Opening balances of the electronic credit ledger (optional)** (if available; enter in matter details). Where: GST portal → Ledgers → Electronic Credit Ledger. Fields: IGST / CGST / SGST balance at the start of the month

Facts to confirm with the client:

- GSTIN
- Return period (YYYY-MM)
- Date the return will be / was filed (for interest and late fee)
- Reverse-charge inward supplies, ITC reversals, imports (not computed unless supplied)

## GST ITC reconciliation (books vs GSTR-2B)

Task id: `gst_itc_reconciliation`

Works from:

- purchase register
- GSTR-2B (JSON/Excel)

Documents to collect:

- **Purchase register for the month** (required; Excel / CSV). Where: Accounting software export (Tally / Busy / Zoho / Excel). Fields: Supplier GSTIN, invoice no, invoice date, taxable value, IGST, CGST, SGST/UTGST
- **GSTR-2B for the same month** (required; JSON (preferred) or Excel). Where: gst.gov.in → Returns Dashboard → select period → GSTR-2B → Download (JSON or Excel). Fields: As downloaded; do not edit
- **Credit notes / debit notes register** (if available; Excel / CSV). Where: Accounting software. Fields: Same columns as the purchase register

Facts to confirm with the client:

- Client's GSTIN
- Return period (YYYY-MM)
- Any invoices booked in a different period (carry-forward) you want considered
- Any ITC reversals already made (Rule 42/43, s.17(5))

## GSTR-9 annual return working

Task id: `gstr9_working`

Works from:

- GSTR-1, GSTR-3B and GSTR-2B for the year (portal JSON)

## GSTR-1 working (monthly)

Task id: `gstr1_working`

Works from:

- sales register

Documents to collect:

- **Sales register for the month** (required; Excel / CSV). Where: Accounting software export. Fields: Invoice no, date, customer GSTIN, place of supply (with State code, e.g. 27-Maharashtra), taxable value, rate %, IGST, CGST, SGST, type (B2B/B2C/Export/SEZ/Exempt/Nil)

Facts to confirm with the client:

- Client's GSTIN
- Return period (YYYY-MM)
- Credit/debit notes, advances and HSN summary (prepared separately)

## Notice reply draft (income-tax / GST)

Task id: `notice_reply`

Works from:

- the notice (PDF / scan)
- annexures if any

Documents to collect:

- **The notice, with its annexures** (required; PDF, scan or photo). Where: Income-tax e-proceedings / GST portal 'View Notices' / email / speed post copy. Fields: Read automatically: section, DIN, period, response date, demand, points raised
- **Supporting documents for each point** (if available; PDF / Excel). Where: Client. Fields: Listed in the reply as enclosures

Facts to confirm with the client:

- Whether the client authorised the firm (Form 27A / vakalatnama)
- Facts for each point raised (the draft leaves them blank)
- Whether a personal hearing / time extension is to be requested

## Tax audit working papers (s.44AB: cash, loans, TDS clauses)

Task id: `tax_audit_workpapers`

Works from:

- year ledger with mode of payment

Documents to collect:

- **Ledger for the year with mode of payment** (required; Excel / CSV (template provided)). Where: Accounting software export (expense, loan and sales ledgers combined). Fields: Date, party, PAN, nature, amount, mode (cash/cheque/bank), direction (payment/receipt/loan taken/loan repaid), section, TDS deducted

Facts to confirm with the client:

- Turnover and the basis of s.44AB applicability
- Whether the cash-payment exceptions of Rule 6DD apply to any entry
- Financial year

## Statutory audit file (TB, lead schedules, materiality, analytics, misstatements)

Task id: `statutory_audit_file`

Works from:

- trial balance (Tally export or the audit-file workbook)

## Company tax computation and 3CD working (AY 2026-27)

Task id: `company_tax_computation`

Works from:

- tax computation workbook inputs

## CMA data / project report for bank finance

Task id: `cma_report`

Works from:

- CMA workbook: actuals, assumptions, loans

## Valuation of shares (DCF, market, NAV)

Task id: `dcf_valuation`

Works from:

- valuation workbook: base-year figures, market data, projections

## Transfer pricing study and Form 3CEB working

Task id: `transfer_pricing_study`

Works from:

- TP workbook: transactions, segmental P&L, comparables

## Financial due diligence (QoE, NWC, net debt, tax)

Task id: `financial_due_diligence`

Works from:

- FDD workbook: financials, monthly NWC, debt-like items, tax exposures

## ROC compliance calendar and meetings

Task id: `roc_compliance`

Works from:

- ROC workbook: calendar status, meetings, events

## GSTR-9C reconciliation statement (audited accounts vs GSTR-9)

Task id: `gstr9c_working`

Works from:

- GST annual-return workbook: audited turnover, adjustments, ITC per books

## Monthly payroll: register, PF / ESI / PT / TDS, payslips, challan reconciliation

Task id: `payroll_monthly`

Works from:

- employee master for the month (basic, DA, HRA, allowances, UAN, state, LOP days)

## Bank branch audit: IRAC classification, provisioning, MOC and the LFAR checklist

Task id: `bank_branch_audit`

Works from:

- advances list from CBS (borrower, facility, outstanding, overdue / out-of-order dates, security, bank class and provision)

## Stock audit: drawing power from the stock statement

Task id: `stock_audit`

Works from:

- stock statement figures and debtors ageing

## Concurrent audit: monthly report with follow-up

Task id: `concurrent_audit_report`

Works from:

- the month's observations

## Internal audit: risk-based plan, RCM, analytics, findings (Condition-Criteria-Cause-Effect-Recommendation), tracker

Task id: `internal_audit`

Works from:

- auditable units with risk scores, the RCM tests, findings
- payments ledger for analytics (optional)

## Other audits: trust / NGO (Form 10B / 10BB, 85% application), co-operative, housing society, PSU (C&AG)

Task id: `other_audit`

Works from:

- audit type
- for a trust: the year's income, application, accumulation and donations

## Litigation case: validity checks, issue map, reply pack, deadlines and the appeal ladder (143(1), 148A / 281, DRC-01)

Task id: `litigation_case`

Works from:

- the notice

## Tax planning memo: property sale (50C, indexation option, 54 / 54F / 54EC / CGAS with dates) and advance tax by quarter

Task id: `tax_planning_memo`

Works from:

- the sale facts and the plans to compare
- the year's income estimate, TDS and capital gains with dates

## Customs and FTP: AA / EPCG export-obligation tracking to the EODC, import duty working, RoDTEP

Task id: `customs_ftp`

Works from:

- the authorisation (number, date, obligation and period as printed)
- bills of entry and shipping bills

## FEMA overseas: ODI (Form ODI, APR by 31 December), ECB (LRN, ECB-2 monthly), LRS limit, compounding

Task id: `fema_overseas`

Works from:

- ODI, ECB or LRS facts

## Transfer pricing compliance: Master File and CbCR applicability, safe harbour, APA, with the dates in the calendar

Task id: `tp_compliance`

Works from:

- group revenue, international transactions, intangibles, parent or not; safe harbour / APA facts

## Virtual CFO: monthly MIS pack (P&L, balance sheet, cash flow, 13-week forecast, KPIs, variances, compliance)

Task id: `mis_pack`

Works from:

- monthly books (Month, Ledger, Group, Amount, Budget)

## IBC support: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_ibc`

## IPO and listed-company work: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_ipo_listed`

## Forensic accounting (FAIS): checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_forensic`

## Ind AS conversion: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_ind_as`

## ESG and BRSR: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_esg_brsr`

## IT and systems audit: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_it_audit`

## KPO practice: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_kpo`

## Family office and succession: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_family_office`

## Startup and fundraising advisory: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_startup`

## Crypto and online gaming taxation: checklist, templates and research starters (no engine; the CA practises)

Task id: `shell_crypto_gaming`

## FEMA reporting: issue of shares to a non-resident (FC-GPR timeline, pricing, checklist)

Task id: `fema_reporting`

Works from:

- issue details: shares, price, funds received, allotment date
- the valuation working (fair value)

## AOC-4 working paper (financial statements filing)

Task id: `aoc4_working`

Works from:

- statutory audit file workbook
- ROC compliance workbook

## MGT-7 working paper (annual return)

Task id: `mgt7_working`

Works from:

- statutory audit file workbook
- ROC compliance workbook
