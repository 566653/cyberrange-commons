# CyberRange Commons
**A community-built, safe-by-design cyber-defense training range powered by synthetic events.**

CyberRange Commons lets educators, students and defenders author portable scenarios, run them locally, investigate simulated telemetry and score defensive decisions. It deliberately does not connect to real targets or execute attack payloads.

## What works today
- JSON scenario format with schema-level validation.
- Deterministic simulation of synthetic security events.
- Defensive investigation tasks with hints and scoring rubrics.
- Local CLI to list and run scenarios.
- Sample scenario, tests and automated CI.

## Quick start
Requires Python 3.10+; no runtime dependencies.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -e ".[dev]"
cyberrange list
cyberrange run scenarios\suspicious-login.json --out attempt.json
py -m unittest discover -s tests -v
```

## Create a scenario
A scenario contains metadata, a synthetic event stream, investigation questions, expected observations and a scoring rubric. See [SCENARIO_AUTHORING.md](docs/SCENARIO_AUTHORING.md).

## Contribute
Everyone can propose scenarios, translations, defensive playbooks, accessibility improvements and code. Start with [CONTRIBUTING.md](CONTRIBUTING.md), respect [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and follow [SECURITY.md](SECURITY.md).

## Roadmap
- Browser-based instructor and learner experience.
- Scenario packs for identity, endpoints, cloud, networks and incident response.
- Multi-language content and instructor guides.
- Team exercises, progress tracking and offline classroom mode.
- Community review and signed scenario packs.

## Safety boundary
The current engine only reads scenario files and evaluates synthetic events. It does not scan networks, exploit vulnerabilities, contact external hosts, collect credentials or execute commands from scenario content. Use only fictional data.

## License
MIT. See [LICENSE](LICENSE).
