# Repository Guidelines

This repository is in its initial setup stage. Read the shared guidance from
[zchi1992/coding-agent-configs](https://github.com/zchi1992/coding-agent-configs)
(root `AGENTS.md` and `docs/SDLC.md`) before repository work; read
`.agent/PLANS.md` there for significant planned changes. Then read this file.

For GitHub Actions changes, read [docs/GITHUB_ACTIONS.md](docs/GITHUB_ACTIONS.md)
and update its workflow inventory when triggers, checks, permissions, credentials,
or the adopted template revision change. Keep executable workflows in this
repository and use a task branch and PR for changes. Do not merge as an agent.

There is no application source or dependency manifest in the repository yet.
The current CI validates repository configuration only. Add project-specific
lint, type, and application tests when the corresponding code is committed;
do not describe these checks as already passing.
