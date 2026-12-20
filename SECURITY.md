# Política de segurança

🇺🇸 English below.

## Versões com correção de segurança

| Versão | Recebe correção |
|---|---|
| 1.x (a mais recente) | ✅ |
| anteriores | ❌ |

## Como relatar uma vulnerabilidade

**Não abra uma issue pública.** Use o relato privado do GitHub:
aba **Security** → **Report a vulnerability**
([link direto](https://github.com/AlberonyReis/wp-elementor-classico/security/advisories/new)).
Só o mantenedor vê o relato.

Ajuda informar: o que acontece, como reproduzir, a versão e o impacto.
**Não mande chaves ou senhas reais**: use valores de exemplo.

Prazos (projeto mantido por uma pessoa, em tempo livre):
- resposta inicial em até **7 dias**;
- correção ou plano em até **30 dias** para problemas confirmados.

Depois da correção, publico uma versão nova e, se você quiser, dou o crédito pelo relato.

## O que é considerado vulnerabilidade aqui

- a ferramenta mostrar, gravar em log ou mandar a senha de aplicativo para outro lugar;
- o mu-plugin liberar o `_elementor_data` para quem não pode editar o post;
- gravar no site sem o `--sim`, ou passar por cima da checagem de conflito e do backup;
- injeção de código (HTML/JS) que a ferramenta grave sem o usuário pedir.

## O que fica de fora

- falhas do WordPress, do Elementor, de outros plugins ou da hospedagem;
- conteúdo que o próprio usuário pediu para gravar (texto ou HTML de propósito);
- quem já tem a senha de aplicativo ou acesso de administrador ao site.

---

# Security policy (English)

- **Supported:** latest 1.x release.
- **Report privately**, never in a public issue: **Security** tab → **Report a vulnerability**
  ([direct link](https://github.com/AlberonyReis/wp-elementor-classico/security/advisories/new)). Don't include real keys or passwords.
- First response within **7 days**; fix or plan within **30 days** for confirmed issues. Credit given if you wish.
- **In scope:** leaking the application password, the mu-plugin exposing `_elementor_data` to users without edit rights, writing without `--sim` or bypassing the conflict check/backup, unintended code injection.
- **Out of scope:** WordPress/Elementor/hosting bugs; content the user deliberately asked to write; attackers who already hold the app password or admin access.
