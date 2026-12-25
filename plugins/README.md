# Ahara plugin marketplace

Add `chris-arsenault/ahara` once, then install the plugins you want. Most
connect to one hosted MCP server, and some include skills. The catalog is
public. Each service checks your account permissions when you connect.

## Choose a plugin

| Plugin ID | What you can do | Required access |
| --- | --- | --- |
| [ahara-practice](ahara-practice/skills) | Write repository documentation and design professional interfaces, with skills alone | None |
| [arconis](arconis/.mcp.json) | Draw diagrams and slides in a shared Arconis canvas | Ahara account |
| [arconis-delivery](arconis-delivery/.mcp.json) | Plan work, edit design documents and review handoffs | Ahara account |
| [pathiel](pathiel/.mcp.json) | Build courses, explore readings and take assessments | Ahara account |
| [vellum-and-vector](vellum-and-vector/.mcp.json) | Generate worlds and edit maps | Ahara account |
| [voltaflora](voltaflora/.mcp.json) | Design synth patches, sequence patterns and use the [songwriting skill](voltaflora/skills/songwriting/SKILL.md) to audition and export takes | Ahara account |
| [tastebase](tastebase/.mcp.json) | Manage recipes and reading recommendations | Tastebase grant |
| [yarnomancy](yarnomancy/.mcp.json) | Storyboard interactive fiction and use [twelve writing skills](yarnomancy/skills) for planning, scenes, characters, comedy, reveals and editing | Yarnomancy grant for the studio; none for the skills |
| [sulion](sulion/.mcp.json) | Manage repository plans and datasets, and [plan features in phases](sulion/skills) | Sulion owner |
| [excella-bidcraft](excella-bidcraft/.mcp.json) | Draft and review proposals in AleXandria | Separate invited collaborator account |

## Install

**Claude web and desktop** — Open **Plugins → Add → Add marketplace → Add
from a repository**. Enter `chris-arsenault/ahara`, open the Ahara marketplace
and choose a plugin.

**Claude Code**

```sh
claude plugin marketplace add chris-arsenault/ahara
claude plugin install pathiel@ahara
```

**Codex CLI**

```sh
codex plugin marketplace add chris-arsenault/ahara
codex plugin add pathiel@ahara
```

Replace `pathiel` with any plugin ID above. Start a new session and follow
the sign-in prompt. In Codex, you can also run `codex mcp login pathiel`.
If you already configured the same endpoint manually, keep only one connection
active to avoid duplicate tools.

## Maintain the catalog

Both clients read [the same marketplace](../.claude-plugin/marketplace.json).
For a new server, copy a plugin folder, update its `.claude-plugin/plugin.json`
and `.mcp.json`, and add its relative path to the marketplace. Use the same
ID for the entry, folder, plugin and server. Set `url` to the full MCP URL
the service advertises for interactive sign-in. Keep credentials out of the
repository. Leave out `.mcp.json` for a plugin that has only skills.

Put each skill in `plugins/<id>/skills/<skill>/` and link to it from the
repository's `skills/` folder. Skills that refer to each other belong in the same
plugin. Bump the plugin version when its configuration or skills change.

From the repository root, run `claude plugin validate . --strict` and
`claude plugin validate plugins/<id> --strict`, substituting the changed plugin ID.
To try an unpublished catalog, substitute `"$PWD"` for the GitHub repository
in the marketplace commands above in a clean client profile.
