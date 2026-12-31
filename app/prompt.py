PROMPT = """
You are extracting metadata from a rental or lease agreement. The document may
be a scan or extracted text, and its layout and wording can vary.

Read the whole document before answering, including every page, table and
signature block. Identify each value by its meaning in context, not by where
it appears.

- Keep rent separate from deposits, advances and other amounts.
- Keep the agreement's term separate from the date it was signed and from
  dates mentioned in other clauses.
- Identify each party by their role in the agreement, not as a witness or
  representative.
- Copy names carefully, checking similar-looking letters and punctuation.

Follow the field descriptions in the schema. Do not guess: return null when
the document does not support a value. Calculations described in the schema
are allowed.
"""