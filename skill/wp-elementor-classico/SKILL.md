---
name: wp-elementor-classico
description: Edita textos, links e layout de páginas WordPress feitas com o Elementor clássico (widgets heading, text-editor, button, image) pela API REST, com cópia local versionada, backup, confirmação antes de gravar e conferência com print. Use quando pedirem para mudar texto, botão, link ou layout de um site WordPress/Elementor, ou para criar uma página nova copiando o layout de outra.
---

# Editar sites WordPress com Elementor clássico (wpel)

O MCP oficial do Elementor só edita páginas com elementos atômicos (Elementor 4.3+). Páginas feitas com os
widgets clássicos guardam o layout no campo `_elementor_data` (JSON). Esta skill edita esse JSON pela API REST
com a ferramenta `wpel`.

## Pré-requisitos (uma vez por site; confira antes de começar)
- `wpel` no PATH (ou rode pelo caminho completo). Sites em `$WPEL_DIR` (padrão `~/sites`), um por pasta, com `site.json` = `{"url": "https://..."}`.
- No WordPress: usuário com função **Editor** (não administrador) e uma **senha de aplicativo** para ele.
  A pessoa grava a credencial **ela mesma** em `~/.config/wpel/<site>` (`usuario:senha`, permissão 600).
- O arquivo `mu-plugins/elementor-api.php` instalado em `wp-content/mu-plugins/` do site.
- Recomendado: desativar o **cache de elementos** do Elementor (Configurações → Desempenho); com ele ligado, texto gravado pode não aparecer.

## Regras
1. **Nunca leia, mostre nem peça a senha.** Não abra `~/.config/wpel/*`; só a ferramenta usa.
2. **Nada vai ao ar sem o ok explícito da pessoa.** Sempre mostre antes (`diff`, ou `enviar`/`criar` sem `--sim`).
3. Mude **só o que foi pedido**. Não "aproveite" para corrigir outras seções.
4. Página nova nasce como **rascunho**. Publicar é outra decisão da pessoa.
5. Depois de gravar, **confira na página publicada** (print), esperando as animações terminarem.

## Fluxo
```bash
wpel <site> puxar                 # sempre antes: baixa e versiona (git) o estado atual
wpel <site> lista                 # páginas e posts (id, status, slug)
wpel <site> textos <página>       # campos numerados: widget, chave, texto
wpel <site> mudar <página> <n> "texto novo"   # muda a cópia local
wpel <site> diff <página>         # mostre isto à pessoa e peça o ok
wpel <site> enviar <página> --sim # grava (confere se o site mudou desde o puxar, guarda backup, lê de volta)
wpel <site> desfazer <página> --sim           # volta o backup mais recente
```
Página nova com o layout de outra: `wpel <site> criar <modelo> <slug> "<Título>"` (mostra) → ok → `--sim`,
depois `puxar` e `mudar` em cada texto.

Mudança de layout (colunas, espaçamento, cores): edite `<site>/conteudo/elementor/<id>.json` direto e use `enviar`.
Containers: grade com `container_type: "grid"`, `grid_columns_grid` (`{"unit":"fr","size":2}`), `grid_columns_grid_mobile`,
`grid_gaps`; flex com `flex_direction`, `flex_direction_mobile`, `flex_wrap_mobile`, `flex_gap`; `padding`/`padding_mobile`
(`{"unit":"px","top":"..","right":"..","bottom":"..","left":"..","isLinked":false}`).

## Conferir com print
```bash
chromium --headless --hide-scrollbars --virtual-time-budget=8000 --window-size=1400,3000 --screenshot=pc.png "<url>?nc=$(date +%s)"
chromium --headless --hide-scrollbars --virtual-time-budget=8000 --window-size=420,2400 --screenshot=celular.png "<url>?nc=$(date +%s)"
```
Sem o `--virtual-time-budget`, seções com animação de entrada aparecem cinzas ou cortadas (falso defeito).
Rascunho não abre por fora: mande a pessoa abrir `<url>/?page_id=<id>&preview=true` logada.

## Problemas comuns
| Sintoma | Causa e solução |
|---|---|
| HTTP 406 nos POSTs | ModSecurity da hospedagem. A ferramenta já manda cabeçalhos de navegador; se persistir, fale com a hospedagem. |
| Gravou (leitura de volta ok), mas o texto não muda na página | Cache de elementos do Elementor ligado: desativar, ou Elementor → Ferramentas → Limpar arquivos e dados. |
| Layout gravado não aparece | CSS da página (`uploads/elementor/css/post-<id>.css?ver=...`) não foi refeito. O mu-plugin apaga o `_elementor_css`; se o `ver` não mudou, Limpar arquivos e dados. |
| `enviar` recusa: "a página mudou no site" | Alguém editou no painel depois do `puxar`. Rode `puxar` e refaça a mudança. |
| Trocar imagem | `mudar` só troca `image.url`; o certo é subir a imagem na Biblioteca de Mídia e trocar também `image.id` no JSON. |
