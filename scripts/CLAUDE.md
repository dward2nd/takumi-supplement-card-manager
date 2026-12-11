# Scripts sandbox

`scripts/` is allowed for **reusable, deterministic, idempotent** automation against the Notion HTTP API — the kind of unit task an agent might invoke. Organized **by language**, not by script name:

- `scripts/typescript/` — runtime: **Bun** (latest stable). One shared `package.json` for all TS scripts. Init with `bun init -y` only when the first TS script is written.
- `scripts/python/` — runtime: **uv** (latest stable, current Python). One shared `pyproject.toml` + `uv.lock`.

Rules:

1. Each language folder has exactly one manifest, shared across all scripts in that language. Never a manifest at the repo root (see the root `CLAUDE.md`).
2. Isolate Notion access in one client module per language. Python: `scripts/python/lib/notion_client.py`. If TypeScript is ever introduced, mirror the pattern under `scripts/typescript/lib/`. Business logic must remain portable to the future app.
3. Mark each script's header with a one-line declaration of what it does and that it is deterministic + idempotent.
