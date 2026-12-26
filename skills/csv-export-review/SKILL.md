---
name: csv-export-review
description: Review a change to a CSV exporter for column shifts, lost values, quoting errors and encoding changes before consumers receive the file.
---

# Review a CSV export

## Steps

1. Find the consumer's expected header sequence, delimiter, quote character,
   encoding and byte order mark policy. Flag any undocumented assumptions.
2. Export the same small set of synthetic records with both versions. Include
   a non-ASCII name, a comma, a double quote, an embedded newline and a final
   empty field. Keep the raw bytes of both files.
3. Inspect the leading bytes for a changed byte order mark. Decode strictly
   with the agreed encoding and check the non-ASCII text against the input.
4. Use a CSV reader with the agreed dialect and newline handling. Read lists
   of fields before mapping them to names. Compare the header as an ordered
   list and check each logical record's width against it. Splitting on commas
   or counting physical lines will misread quoted fields.
5. Compare parsed values by column. Check that a quoted comma or newline
   stays in one field and that doubled quotes decode to one literal quote.

## Example regression

Before (three fields, including an empty note)

```csv
id,name,note
7,"Díaz, Ana",
```

After (the note column is missing from the data row)

```csv
id,name,note
7,"Díaz, Ana"
```

## Regression test

Run the exporter on the before example plus a second record with the note
`He said "yes"` followed by a newline and `again`. Parse the output and
assert the exact header, two data records, and three fields per record.
Assert the first row equals `["7", "Díaz, Ana", ""]` and the second note
matches the original text including the newline. The after example must
fail the width check even if a mapping reader would supply a default.

## Output

Report each mismatch with the logical record number, column, expected and
actual values from the fixture, and the consumer impact. List the checks
run and any unverified assumptions.
