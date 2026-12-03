# Harness

The scripts that prepare each agent's workspace, run it, and collect and redact
its output will live here. They arrive in Phase 2.

`config.json` holds the shared settings. The time limit is the same for every
agent, and it is the only limit the agents are told about.

`cli_version` and `model_id` in `agents/*.json` are pinned in Phase 2 and 3,
after checking each company's current docs.
