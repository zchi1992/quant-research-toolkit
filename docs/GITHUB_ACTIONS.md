# GitHub Actions

## Workflow inventory

| Workflow | Trigger | Checks or purpose | Credentials |
| --- | --- | --- | --- |
| `.github/workflows/ci.yml` | Push and pull request | Commit whitespace, workflow YAML syntax, local Markdown file links | Read-only `GITHUB_TOKEN` |
| `.github/workflows/bot-pull-request.yml` | Manual dispatch on `main` | Open or locate a PR from a same-repository task branch | Repository-scoped `zchi1992-agent` installation token |

The bot workflow was copied from
[`coding-agent-configs/templates/github-workflows/bot-pull-request.yml`](https://github.com/zchi1992/coding-agent-configs/blob/d139d6ea4e91f53244bd7d8d7b80ddb6f21de8c6/templates/github-workflows/bot-pull-request.yml)
at revision `d139d6ea4e91f53244bd7d8d7b80ddb6f21de8c6`, with no local changes.
The shared [GitHub Actions guidance](https://github.com/zchi1992/coding-agent-configs/blob/main/docs/GITHUB_ACTIONS.md)
defines adoption and update policy. Changes to the shared template require a
separate reviewed PR here; update the recorded revision when adopting them.

## Bot PR repository setup

1. Install the `zchi1992-agent` GitHub App for this repository with
   **Contents: read** and **Pull requests: write** permissions.
2. In repository **Settings → Environments**, create `bot-pull-request`.
   Restrict its deployment branch policy to `main`, and choose approval
   rules according to the repository owner's policy.
3. In **Settings → Environments → bot-pull-request**, add
   `AGENT_APP_CLIENT_ID` under **Environment variables** and
   `AGENT_APP_PRIVATE_KEY` under **Environment secrets**.
   Use the App's Client ID (distinct from its App ID) and the full PEM
   private key contents. Find the Client ID in the App's settings under
   **Personal settings → Developer settings → GitHub Apps → zchi1992-agent →
   Edit**; manage keys under **Credentials → Key pairs**. Keep the private
   key out of Git and documentation.
4. After the workflow is merged on `main`, push a task branch and run
   `gh workflow run bot-pull-request.yml --repo zchi1992/quant-research-toolkit --ref main -f head=TASK_BRANCH -f title="PR title" -f body="Purpose and verification"`.
   Review the Actions run and the resulting PR author.

The bot workflow does not check out or execute task-branch code, and it does
not approve or merge PRs. If a PR from the same head to `main` already exists,
the workflow returns its URL without updating its title or body. The App
credentials and environment settings are managed in GitHub, outside this
repository. CI does not require App credentials.

## CI scope

The current CI checks only whitespace, workflow YAML syntax, and local Markdown
file destinations. YAML syntax checking does not validate the full GitHub
Actions schema. This repository has no application code, dependency lockfile,
or application tests yet. Add project-specific checks when those files arrive,
and update this inventory. Configure the `validate` job as a required check
where repository rules support it; the owner manages branch rules and review.
