# india-business-doc-templates

Plain-English fill-in templates for Indian interior design and contracting businesses, with a tiny render engine:

| Template | Use |
| --- | --- |
| `quotation_acceptance` | Client accepts a quotation (letter of intent) |
| `change_order` | Variation after the scope is signed |
| `work_order` | Work order to a vendor or contractor |
| `extension_of_time_notice` | New completion date, with the reason |
| `payment_reminder` | Amount due, with paid-so-far and bank details |
| `handover_certificate` | Completion, open snags, defect liability |
| `client_nda` | Mutual non-disclosure |

Every commercial term is a placeholder (`{payment_terms}`, `{defect_liability_period}`, `{jurisdiction}`…), so you set your own terms.

## Use

```python
from doc_templates import list_templates, placeholders, load, render, to_html

placeholders(load("work_order"))           # fields to fill
md = render("work_order", values)          # raises MissingFields if anything is missing
md = render("work_order", values, strict=False)   # gaps become ________ to fill by hand
html = to_html(md, title="Work order")      # print or turn into a PDF
```

## Important

These are starting points, **not legal advice**. Have a lawyer review them for your business and state before use.

## Contribute

New templates (site visit report, snag list, warranty card, AMC agreement), and fixes to the wording, are welcome.

## Licence

MIT. Maintained by [Hexaspace](https://hexaspace.in).
