# wp-elementor-classico (wpel)

[![tests](https://github.com/AlberonyReis/wp-elementor-classico/actions/workflows/testes.yml/badge.svg)](https://github.com/AlberonyReis/wp-elementor-classico/actions/workflows/testes.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25459398.svg)](https://doi.org/10.5281/zenodo.25459398)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

🇧🇷 [Leia em português](README.md)

![How it works diagram](docs/diagrama.en.svg)

A command-line tool plus a **Claude Code** skill to edit WordPress sites built with **classic Elementor**
widgets (heading, text, button, image) through the REST API — with a git-versioned local copy, a backup before every
write, explicit confirmation and undo.

> The CLI messages and commands are in Portuguese (`puxar` = pull, `textos` = texts, `mudar` = change,
> `enviar` = push, `desfazer` = undo, `criar` = create, `lixeira` = trash, `--sim` = yes).

## Why

The official Elementor MCP (4.3+) only edits pages made of **atomic elements**. Most existing sites use the classic
widgets, which store the layout in the `_elementor_data` field (a JSON document). WordPress does not expose that field
through the API; the bundled mu-plugin exposes it **only to users who can already edit that post** and clears
Elementor's cache when it changes.

## Commands

| Command | What it does |
|---|---|
| `wpel <site> puxar` | Downloads pages, posts and the Elementor JSON into `<site>/conteudo/`, committing to git (history and backup). |
| `wpel <site> lista` | Lists pages and posts. |
| `wpel <site> textos <page>` | Shows the editable fields, numbered (headings, texts, buttons, links, images). |
| `wpel <site> mudar <page> <n> "text"` | Changes field `n` in the local copy. |
| `wpel <site> diff [<page>]` | Shows what changed. |
| `wpel <site> enviar <page> [--sim]` | Without `--sim` it only shows. With `--sim`: checks nobody changed the site since `puxar`, saves a backup, writes, reads it back to verify and commits. |
| `wpel <site> desfazer <page> [--sim]` | Restores the latest backup. |
| `wpel <site> criar <template> <slug> "<Title>" [--sim]` | Creates a new **draft** page with the layout of the template page. |
| `wpel <site> lixeira <posts\|pages> <id>... [--sim]` | Moves to the trash (restorable). |

`<page>` accepts the id or the slug.

## Install

**On the machine running Claude Code** (Python 3.10+ and git):
```bash
install -m 755 wpel ~/.local/bin/wpel
mkdir -p ~/sites/mysite && echo '{"url": "https://mysite.example"}' > ~/sites/mysite/site.json
echo 'backup/' > ~/sites/mysite/.gitignore
```

**On WordPress** (once per site, ~10 min):
1. Create a user with the **Editor** role (no admin needed: it can't install plugins or change settings).
2. In that user's profile, generate an **application password**.
3. Store the credential without it showing on screen or in shell history:
   ```bash
   mkdir -p ~/.config/wpel && chmod 700 ~/.config/wpel
   read -rsp 'application password: ' S; echo; printf 'USERNAME:%s' "$S" > ~/.config/wpel/mysite; unset S
   chmod 600 ~/.config/wpel/mysite
   ```
4. Copy `mu-plugins/elementor-api.php` to the site's `wp-content/mu-plugins/` (cPanel File Manager or SFTP).
   "Must-use" plugins are always on and can't be deactivated by accident.
5. Recommended: Elementor → Settings → Performance → disable the **element cache**.
6. Test: `wpel mysite puxar && wpel mysite lista`.

The sites folder can be changed with `WPEL_DIR` (default `~/sites`).

**Claude Code skill:**
```bash
cp -r skill/wp-elementor-classico ~/.claude/skills/
```
Then just ask, e.g. *"change the footer phone number on mysite"*. The skill tells Claude to pull, show the diff, wait
for your OK, write and check the live page with a screenshot.

## Security

- **Editor** user + application password: revocable at any time from the profile, without changing anyone's password.
- The credential lives outside the versioned folder, mode 600. The skill forbids Claude from reading or printing it.
- Every write requires `--sim`; without it, commands only show what they would do. The previous JSON is saved to
  `<site>/backup/` before writing.
- The mu-plugin only exposes the field to users with `edit_post` on that post.

## Limits

- Edits page content; the **theme's** header/footer and Elementor settings stay in the dashboard.
- Changing an image with `mudar` only swaps the URL; ideally upload it to the Media Library and also update `image.id` in the JSON.
- Pages with Elementor 4.3+ **atomic** elements: use the official Elementor MCP.
- Some hosts' ModSecurity rejects API POSTs from scripts (HTTP 406); the tool already sends browser-like headers.

## Tests

```bash
python3 testes/teste_wpel.py
```
Offline tests (no WordPress needed); they also run on every push.

## Contributing

Every contribution is welcome: bug reports, ideas, docs, translations or code. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Reporting a vulnerability

Please don't open a public issue: see [`SECURITY.md`](SECURITY.md) (private reporting on GitHub).

## Citing

See [`CITATION.cff`](CITATION.cff) or the "Cite this repository" button on GitHub.

## License

MIT — see [`LICENSE`](LICENSE).
