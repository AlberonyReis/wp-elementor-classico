# wp-elementor-classico (wpel)

[![testes](https://github.com/AlberonyReis/wp-elementor-classico/actions/workflows/testes.yml/badge.svg)](https://github.com/AlberonyReis/wp-elementor-classico/actions/workflows/testes.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25459398.svg)](https://doi.org/10.5281/zenodo.25459398)
[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green.svg)](LICENSE)

🇺🇸 [Read in English](README.en.md)

![Diagrama de funcionamento](docs/diagrama.pt-BR.svg)

Ferramenta de linha de comando + skill para o **Claude Code** editar sites WordPress feitos com o
**Elementor clássico** (widgets: título, texto, botão, imagem) pela API REST — com cópia local versionada no git,
backup antes de cada gravação, confirmação explícita e desfazer.

> *English summary: a small CLI (Python stdlib) plus a Claude Code skill to safely edit classic-widget Elementor
> pages through the WordPress REST API: local git-versioned copy, numbered text fields, diff, backup before every
> write, conflict check, read-back verification and undo. Works with an Editor-role user and an application
> password. Docs below are in Portuguese.*

## Por que existe

O MCP oficial do Elementor (4.3+) só edita páginas com **elementos atômicos**. A maioria dos sites existentes usa
os widgets clássicos, que guardam o layout no campo `_elementor_data` (um JSON). O WordPress não expõe esse campo
na API; o mu-plugin daqui libera **só para quem já pode editar o post** e limpa o cache do Elementor quando ele muda.

## O que dá para fazer

| Comando | O que faz |
|---|---|
| `wpel <site> puxar` | Baixa páginas, posts e o JSON do Elementor para `<site>/conteudo/`, com commit no git (serve de histórico e backup). |
| `wpel <site> lista` | Lista páginas e posts. |
| `wpel <site> textos <página>` | Mostra os campos editáveis numerados (títulos, textos, botões, links, imagens). |
| `wpel <site> mudar <página> <n> "texto"` | Muda o campo `n` na cópia local. |
| `wpel <site> diff [<página>]` | Mostra o que mudou. |
| `wpel <site> enviar <página> [--sim]` | Sem `--sim` só mostra. Com `--sim`: confere se ninguém mexeu no site desde o `puxar`, guarda backup, grava, lê de volta para conferir e faz commit. |
| `wpel <site> desfazer <página> [--sim]` | Devolve o último backup. |
| `wpel <site> criar <modelo> <slug> "<Título>" [--sim]` | Cria uma página nova em **rascunho** com o layout da página modelo. |
| `wpel <site> lixeira <posts\|pages> <id>... [--sim]` | Manda para a lixeira (dá para restaurar). |

`<página>` aceita o id ou o slug.

## Instalação

**No servidor/PC onde roda o Claude Code** (Python 3.10+ e git):
```bash
install -m 755 wpel ~/.local/bin/wpel
mkdir -p ~/sites/meusite && echo '{"url": "https://meusite.com.br"}' > ~/sites/meusite/site.json
echo 'backup/' > ~/sites/meusite/.gitignore
```

**No WordPress** (uma vez por site, ~10 min):
1. Crie um usuário com a função **Editor** (não precisa de administrador: ele não instala plugins nem muda configurações).
2. Em Usuários → Perfil desse usuário, gere uma **senha de aplicativo**.
3. Grave a credencial sem ela aparecer na tela nem ficar no histórico:
   ```bash
   mkdir -p ~/.config/wpel && chmod 700 ~/.config/wpel
   read -rsp 'senha de aplicativo: ' S; echo; printf 'USUARIO:%s' "$S" > ~/.config/wpel/meusite; unset S
   chmod 600 ~/.config/wpel/meusite
   ```
4. Copie `mu-plugins/elementor-api.php` para `wp-content/mu-plugins/` do site (Gerenciador de Arquivos do cPanel ou SFTP).
   Plugins "must use" ligam sozinhos e não aparecem para desativar por engano.
5. Recomendado: Elementor → Configurações → Desempenho → desative o **cache de elementos**.
6. Teste: `wpel meusite puxar && wpel meusite lista`.

**Skill do Claude Code:**
```bash
cp -r skill/wp-elementor-classico ~/.claude/skills/
```
Depois é só pedir em português: *"troca o telefone do rodapé do meusite"*. A skill manda o Claude puxar, mostrar a
diferença, esperar o seu ok, gravar e conferir com print.

## Testes

```bash
python3 testes/teste_wpel.py
```
Testes sem internet (não precisam de WordPress); também rodam a cada envio ao GitHub.

## Segurança

- Usuário **Editor** + senha de aplicativo: dá para revogar a qualquer momento no perfil, sem trocar a senha de ninguém.
- A credencial fica fora da pasta versionada, com permissão 600. A skill proíbe o Claude de ler ou mostrar esse arquivo.
- Toda gravação exige `--sim`; sem ele, só mostra. Antes de gravar, guarda o JSON anterior em `<site>/backup/`.
- O mu-plugin só libera o campo para quem tem `edit_post` naquele post.

## Limites

- Edita o conteúdo das páginas; cabeçalho e rodapé do **tema** e configurações do Elementor ficam no painel.
- Trocar imagem pelo `mudar` só troca o endereço; o ideal é subir na Biblioteca de Mídia e ajustar também o `image.id` no JSON.
- Páginas com elementos **atômicos** do Elementor 4.3+: use o MCP oficial do Elementor.

## Como contribuir

Toda contribuição é bem-vinda: problemas, ideias, documentação, traduções ou código. Veja o [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Segurança: relatar vulnerabilidade

Não abra issue pública: veja o [`SECURITY.md`](SECURITY.md) (relato privado pelo GitHub).

## Como citar

Veja o [`CITATION.cff`](CITATION.cff) ou o botão "Cite this repository" no GitHub.

## Licença

MIT — ver [`LICENSE`](LICENSE).
