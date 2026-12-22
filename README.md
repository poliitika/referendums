# Referendums

National yes/no referendums, one UTF-8 JSON snapshot per country. [Estonia](data/ee.json) covers the 1991 independence referendum, the 1992 constitutional vote and the 2003 vote on EU accession and a constitutional amendment. This is not a complete historical series.

Use the [schema](referendums.schema.json) and the pair `(referendum ID, question key)` to find a result. For example, `ee:referendum:1992-06-28` has `main` and `additional` questions. They belong to the same polling day but have different participation counts. Never sum their `voters` to count people.

- `text` preserves the ballot language. `outcome` records the official decision, not a universal majority rule or the date a law took effect.
- `turnout_denominator` and `voters` refer to each question. `ballot_recipients` counts people issued a ballot, not necessarily participants. `turnout_percent` is omitted when the source provides only counts. Check `flags` before calculating or comparing percentages. `yes_votes + no_votes = valid_ballots`; add `invalid_ballots` to get `voters`.
- When available, `reporting_units` partitions the result by source label. These are not permanent geographic IDs. `overseas_unit` identifies a separate row; `overseas_subset` gives counts already inside the named `included_in` row. Neither adds votes to the total.

[Usage and version pins](docs/USAGE.md) · [Sources, checks and corrections](docs/CONTRIBUTING.md)

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.
