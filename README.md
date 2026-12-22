# Referendums

National yes/no referendums, one UTF-8 JSON snapshot per country. [Estonia](data/ee.json) covers the February 1923, August 1932, June and October 1933, and February 1936 referendums, the 1991 independence referendum, the 1992 constitutional vote and the 2003 vote on EU accession and a constitutional amendment. Historical coverage is partial.

Use the [schema](referendums.schema.json) and the pair `(referendum ID, question key)` to find a result. The ID and `referendum_date` use the first regular polling day. Multi-day polls also record the last day in `referendum_end_date`. The two questions in `ee:referendum:1992-06-28` have their own participation counts. Never sum their `voters` to count people.

- `text` preserves the original language. When `text_basis` is `proposal_title`, it gives the published title of the proposal. Otherwise it gives the ballot question. `outcome` records the official decision under the applicable rules.
- `turnout_denominator` and `voters` refer to each question. `ballot_recipients` counts people issued a ballot. Check `flags` before calculating or comparing turnout percentages. Valid ballots comprise yes, no and any separately reported `neutral_votes`. Add invalid ballots and any separately reported `empty_envelopes` to get `voters`.
- When available, `reporting_units` partitions the result by source label. These are not permanent geographic IDs. `overseas_unit` identifies a separate row; `overseas_subset` gives counts already inside the named `included_in` row. Neither adds votes to the total.

[Usage and version pins](docs/USAGE.md) · [Sources, checks and corrections](docs/CONTRIBUTING.md)

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.
