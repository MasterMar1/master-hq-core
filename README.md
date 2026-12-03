# MASTER HQ Core

Local-first multi-agent task planning for independent builders.

**Experimental prototype.** Independent project, not affiliated with Anthropic.

## Quick start

Python 3.10+; no dependencies.

```sh
python3 hq.py agents
python3 hq.py demo creative "Draft a product launch post"
python3 -m unittest discover -s tests -v
```

The demo generates a deterministic task plan, not an AI response. Live Claude Code integration, durable orchestration, Discord and a 3D dashboard are roadmap items. Agent definitions are reusable starting points for Claude Code.

Master Bruce (BIG BOSS) coordinates nine specialists. Leovinci is dormant by default.

No external actions or paid API calls are performed by the demo. Routing is advisory, not a security sandbox.

See ROADMAP.md, SECURITY.md and docs/README.fr.md. License: MIT.
