# WordPress blog media readback and complete inventories

Use the maintained blog helper through the existing encrypted credential
contract. Preserve manifest hashes, exact reviewed snapshots, separate publication
authority and independent public verification. These fixes add no public-save
authority and do not weaken the single-mutation/reconciliation rules.

## Read an existing attachment

```powershell
& 'Tools/WordPress Blog API/wordpress_blog_api.ps1' -Mode ReadMedia `
  -MediaId 123 -ReceiptOut NEW-READ-RECEIPT.json
```

Use the real returned attachment ID. This is a non-mutating native Media API read.
It permits recovery after an interrupted verification without repeating the
upload. A read receipt does not establish how the media appears on a public page.

WordPress may set `source_url` to a generated `-scaled` display image while keeping
the uploaded file under `media_details.original_image`. Upload verification
resolves that original basename against the display URL, records both identities
and checks the original bytes against the approved local hash. The helper rejects
absolute URLs, traversal and directory components in the original-image basename.
The display derivative remains a separate object; its hash need not equal the
uploaded original. Run `test-original-media.ps1` for the no-network regression.

## Stop collections at their declared last page

```mermaid
flowchart LR
    A[Read first native collection page] --> B[Read X-WP-TotalPages]
    B --> C{More declared pages?}
    C -->|Yes| D[Read next page and retain records]
    D --> B
    C -->|No| E[Return complete collection]
```

This is an illustrated control flow, not a screenshot or completion receipt.

Collection length alone cannot tell whether another page exists. A collection
with exactly 100 posts fills page one, but WordPress rejects page two. A loop
that continues whenever it sees 100 items therefore fails on a valid inventory.
The helper now reads native `X-WP-TotalPages` through a response-header reference
and stops at that page. Empty arrays remain empty, and 101 items still require
two reads. Missing, malformed or excessive page counts remain explicit holds.

| Synthetic inventory | Native declared pages | Post-page requests |
| --- | ---: | ---: |
| 0 records | 0 | 1 initial request |
| 100 records | 1 | 1 |
| 101 records | 2 | 2 |
| 200 records | 2 | 2 |

The actual PowerShell entrypoint regressions simulate those native responses,
reject a request past the declared last page, and retain the existing manifest,
duplicate-slug, schedule, stale-review and uncertain-write checks. This static
API behaviour has no useful screen motion to capture; the control-flow diagram,
request-count assertions and native receipts are the appropriate evidence.

Preview `blog-api-readback-routes.json` with `--check` before applying it. The
route recognises exact published and locally reviewed predecessor helper bytes,
retains the installed guide's surrounding text and verifies the repeat preview.
An edited unknown predecessor remains a conflict, not permission to overwrite it.
