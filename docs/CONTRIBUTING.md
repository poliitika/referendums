# Sources and corrections

Use the [election calendar](https://www.valimised.ee/en/previous-elections) for polling dates. For 1992 and 2003 the records link to the election archive and the relevant PDF pages of [Valimised Eestis 1992–2015](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf). Page numbers below count PDF pages, not printed folios.

## Estonia

- **3 March 1991:** the [organising decision](https://www.riigiteataja.ee/akt/30348) sets the question and decision rule. The [4 March protocol confirmed on 11 March](https://www.riigiteataja.ee/akt/13069820) supplies the national totals and reporting coverage. Use the 948,130 participants, not 949,354 ballot recipients, against 1,144,309 people on the rolls. The protocol gives counts, not a turnout percentage. Valid ballots are the sum of yes and no. `approved` means a majority supported restoration; it does not date restoration itself. The electorate was based on residence rules, not a citizenship requirement. Do not equate it with the 1992 electorate.
- `reporting_voting_districts` counts districts that submitted protocols, not aggregate geographical rows. The protocol lists 1,001 reporting out of 1,008 `voting_districts`. Do not impute any votes or assume that seven districts had zero participation.
- **28 June 1992:** the [archive](https://www.valimised.ee/et/valimiste-arhiiv/rahvahaaletused/rahvahaaletus-eesti-vabariigi-pohiseaduse-eelnou-pohiseaduse) supplies both questions, national participation and reporting labels. The commission decisions on PDF p. 20 confirm the counts and outcomes. Compare the national table on p. 22 and the 25 rows on pp. 23–24. Match the two web tables by label and exclude `KOKKU`. Use counts, not regional percentages: the printed and web tables use different bases.
- On p. 23 the single participation column uses main-question respondents. For either question use its own yes, no and invalid counts to recover unit participation. Additional ballots can exceed main ballots in a unit despite being 230 fewer nationally. Both published national rates are 66.8%; the `questions` flag explains why recalculating the additional rate gives 66.7%.
- `Lisajaoskonnad` means voting abroad here (pp. 23–24, footnotes). It is one of the 25 reporting units for each question.
- **14 September 2003:** the [archive](https://www.valimised.ee/et/valimiste-arhiiv/rahvahaaletused/rahvahaaletus-euroopa-liiduga-uhinemise-ning-eesti-vabariigi) supplies national participation and 17 reporting units. Use the single combined ballot question in the [organising decision](https://www.riigiteataja.ee/akt/623093) and on p. 21 and the commission decision on p. 22. In pp. 25–26, `sh välisriigid` is a subset of Tallinn, not an 18th unit. Its 2,768 ballots include 2,583 yes, 174 no and 11 invalid. Do not infer residence from the reporting unit.

## Proposing a change

Identify the country, polling day, question key and affected field in an issue, commit or pull request. Include an official HTTPS source and table or page. Keep existing keys stable. Put evidence in the record's `sources` and the snapshot's `sources`. Advance `retrieved_on` when updating the snapshot, not for an unchanged check.

If evidence conflicts, add a record-level `flags` entry with `checked_on` (ISO date), `source` and a short English `comment` identifying the uncertainty. Name the `field` if applicable; include the question key in the comment for `questions`. Remove only resolved flags and omit an empty array. Never add individual voter data.

Run `python3 -B -m unittest discover -s tools` from this repository. From the parent of sibling checkouts run `python3 -I .github/tools/validate.py referendums` with `jsonschema` 4.18+ installed. For each new country check the official decisions, counting rules, units, totals and source reuse conditions independently.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
