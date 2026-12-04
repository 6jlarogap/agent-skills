# Agents, handover, MOAH, TRIZ, and Minto Pyramid skills for Codex

The `agents` skill routes work to the designated executor. The `handover` skill defines when to save or resume project context. The `moah` skill maintains the wiki view of handoffs. The installer puts all five skills in your user skill directory and adds the full `agents` and `handover` instructions to the global Codex instruction file. Those two skills apply when starting or resuming a session and keep their usual triggers during the session. The embedded handover instructions link to `moah` for wiki maintenance.

The `triz` skill is an on-demand guide to resolving design and process tradeoffs. The `minto-pyramid` skill is an on-demand guide to structuring writing with Barbara Minto’s Pyramid Principle.

## Install

Clone the repository, then run the installer with Python 3.

```sh
git clone https://github.com/6jlarogap/agent-skills.git
cd agent-skills
python3 install.py
```

The skills are installed under `~/.agents/skills`. The installer uses `$CODEX_HOME` when set and `~/.codex` otherwise. It adds or refreshes a delimited block in `AGENTS.override.md` when that file contains non-whitespace text, or in `AGENTS.md` otherwise. Text outside the block is preserved. Restart Codex and open a fresh session to verify the installation. Older sessions can retain earlier context. [Codex skills](https://developers.openai.com/codex/skills)

## Update

Run the same command from the updated checkout. Identical installed skill directories are reused. If a directory differs, installation stops and reports its path. Move each reported directory somewhere outside `~/.agents/skills` using an unused backup name, then rerun the installer. For example, for the `agents` skill run these commands.

```sh
backup_dir=$(mktemp -d)
mv "$HOME/.agents/skills/agents" "$backup_dir/"
python3 install.py
```

## How Codex applies these instructions

Codex loads global instructions at session startup, then adds instructions from the project. Instructions closer to the working directory take precedence, and the configured `project_doc_max_bytes` budget limits the instruction chain. Keep the managed block inside that budget. If you later change the effective global file by creating or removing a nonempty override, rerun the installer so that file contains the block. [Codex instruction files](https://developers.openai.com/codex/agent-configuration/agents-md)

Routing and handovers rely on the session model following the instructions. The models, subagent capability, and permissions available in your client and account determine which routes can run. The `agents` skill calls for reporting unavailable models or tools instead of substituting another executor. The installer writes the skills and the instruction block only.

## Check

On Codex CLI versions with `debug prompt-input`, run this in the project where you intend to work. Seeing both markers confirms that the instruction block reaches the model's input for that directory.

```sh
codex debug prompt-input 'Installation check' | grep -oF \
  -e '<!-- BEGIN agent-skills session instructions -->' \
  -e '<!-- END agent-skills session instructions -->'
```

To run the installer tests from the checkout, use Python's test runner.

```sh
python3 -B -m unittest -v test_install
```

The tests run the installer with isolated temporary home and configuration directories.
