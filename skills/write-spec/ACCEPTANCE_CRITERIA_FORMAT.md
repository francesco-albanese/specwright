# Acceptance criteria {Spec name}

Give each criterion a unique ID. Draft IDs as `AC-01`, `AC-02`, and so on. Put each
definition in a Markdown table row or list item. Run the ID script from the write-spec
skill to add the permanent spec-name prefix. Do not reuse retired IDs.

Example after running the script for `payments-v1`:

| ID | Given | When | Then |
| --- | --- | --- | --- |
| PAYMENTS-V1-AC-01 | Date and status filters are applied | I select Export PDF | A PDF contains only the filtered rows, up to 500 rows |
