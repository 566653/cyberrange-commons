# Contributing to CyberRange Commons

We welcome educators, defenders, students, translators, developers and researchers.

## Contributions
- New synthetic scenarios and investigation questions.
- Defensive playbooks and scoring rubrics.
- Scenario validation, tests, UX, accessibility and translations.
- Documentation and lesson plans.

## Safety requirements
- Scenarios must use fictional hosts, accounts, addresses and events.
- No real targets, exploit code, malware, credential harvesting or destructive steps.
- The engine must not execute commands or fetch remote scenario content.
- Clearly label learning assumptions and expected answers.

## Pull request checklist
1. Explain the learning objective.
2. Validate the scenario with the CLI.
3. Add or update tests.
4. Include instructor notes and a scoring rubric.
5. Run `python -m unittest discover -s tests -v`.
6. Follow the Code of Conduct.

Contributions are licensed under MIT.
