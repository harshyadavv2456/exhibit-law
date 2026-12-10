# Document-reading signatures

How the reader recognises a document before reading it. A spreadsheet is matched by its column headings (any one set of headings below, after lower-casing and removing spaces and punctuation); a PDF by phrases on its first pages; a file name gives a hint only when nothing else decides. Department notices are recognised first, so a notice quoting Form 26AS is never filed as Form 26AS.

## Spreadsheets: column headings

| Document | Any of these heading sets |
|---|---|
| ais | {informationcategory, reportedvalue}; {informationdescription, informationsource}; {category, information, reported, value} |
| capital gains statement | {buy, scrip, sell}; {buydate, selldate}; {purchasedate, saledate}; {buy, scheme, sell}; {boughton, soldon} |
| sales register | {customer, invoice, taxable}; {invoice, placeofsupply, taxable}; {customer, rate, taxable} |
| purchase register | {gstin, invoice}; {invoice, supplier, taxable}; {gstin, invoiceno}; {gstin, invoicenumber, taxablevalue} |
| gstr2b | {gstinofsupplier, invoicenumber}; {gstinofsupplier, invoiceno}; {gstinofsupplier, taxablevalue} |
| bank statement | {balance, date, narration}; {balance, date, description}; {balance, txndate}; {balance, date, particulars} |
| asset schedule | {asset, value}; {category, description, value}; {assettype, value}; {category, particulars, value} |
| liability schedule | {amount, liability}; {amount, lender}; {amount, creditor}; {loan, outstanding} |
| audit ledger | {amount, direction, mode, party}; {amount, mode, nature, party} |
| salary register | {employee, gross, regime}; {employee, grosssalary, tds} |
| challan | {amount, bsr, challan}; {amount, bsr, section} |
| tds ledger | {party, section, tds}; {gross, pan, party, section}; {deducted, party, section} |
| trial balance | {credit, debit, ledger}; {account, credit, debit} |
| income deduction schedule | {amount, section, type}; {amount, description, head, section} |

## PDFs: phrases on the first pages

| Document | Pattern (regular expression) |
|---|---|
| notice | `intimation under section 1?43\s*\(\s*1&#124;show cause notice&#124;notice under section (?:142&#124;143&#124;148a?&#124;156&#124;270a?&#124;274&#124;281)\b&#124;form gst drc-?0?1a?\b&#124;\basmt-?10\b&#124;notice of demand` |
| tis | `taxpayer information summary` |
| ais | `annual information statement \(ais&#124;ais - form 168&#124;annual information statement \(part` |
| itr ack | `indian income tax return acknowledgement` |
| itr form pdf | `form\s*itr-?\d.{0,40}indian income tax return&#124;\bitr-?[1-7]\b.{0,80}indian income tax return` |
| form130 | `form no\.? ?130\b&#124;part c \(annexure-?i\)&#124;section 395` |
| form16 | `form no\. ?16\b&#124;certificate under section 203&#124;part b \(annexure\)` |
| form26as | `annual tax statement&#124;form 26as&#124;details of tax deducted at source` |
| ais | `annual information statement` |
| capital gains statement pdf | `capital gains? statement&#124;tax p ?& ?l&#124;realised (?:profit&#124;gain)` |
| bank statement | `statement of account&#124;account statement&#124;closing balance` |
| property doc | `sale deed&#124;conveyance&#124;agreement to sell&#124;stamp duty` |
| balance sheet | `balance sheet` |

## File names: hints

| Document | Pattern |
|---|---|
| monthly books | `monthly.?books&#124;mis.?(data&#124;books)&#124;management.?accounts` |
| payroll master | `payroll&#124;employee.?master&#124;pay.?register` |
| advances portfolio | `advances?.?(list&#124;portfolio)&#124;irac&#124;npa.?list&#124;loan.?portfolio` |
| ap payments | `vendor.?payments?&#124;payments?.?(ledger&#124;register&#124;listing)&#124;\bap.?payments` |
| lower deduction certificate | `lower.?deduction&#124;\b197\b.{0,20}cert&#124;cert.{0,20}\b197\b` |
| remittance 15cb | `15\s?c[ab]&#124;form.?14[56]\b&#124;remittance` |
| fema issue | `fc.?gpr&#124;fc.?trs&#124;\bfema\b&#124;rights.?issue` |
| form26as | `26as&#124;form.?26` |
| ais | `\bais\b&#124;annual.?information` |
| form16 | `form.?16` |
| gstr2b | `gstr.?2b&#124;2b` |
| gstr3b | `gstr.?3b&#124;3b` |
| gstr1 | `gstr.?1\b` |
| bank statement | `bank&#124;statement&#124;passbook` |
| purchase register | `purchase` |
| asset schedule | `asset` |
| liability schedule | `liabilit&#124;loan` |
| balance sheet | `balance.?sheet` |
| trial balance | `trial` |
| interest certificate | `interest.?cert` |
| property doc | `sale.?deed&#124;agreement&#124;registry&#124;property&#124;valuation` |
| id proof | `pan&#124;aadhaar&#124;passport` |
