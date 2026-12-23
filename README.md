# amazinghub-site

Páginas públicas e estáticas da Amazing Hub (GitHub Pages, domínio `amazinghub.app`). Cada app tem a sua pasta.

- `index.html`: página da Amazing Hub com a lista de apps.
- `happyscreen/index.html`: página inicial do HappyScreen (exigida pelo Branding do Google), 5 idiomas.
- `happyscreen/privacy/`: política de privacidade (pt-BR em `index.html`; `en`, `es`, `ja`, `zh-TW`).
- `happyscreen/vega/`: política de privacidade do HappyScreen para Fire TV com Vega (inglês em `index.html`; `pt-BR`, `es`,
  `ja`, `zh-TW`).
- `happyscreen/oauth/callback.html`: recebe o retorno do login do Google no celular e o repassa para a TV na rede
  local. Não guarda nem envia dados para outros servidores.
- `soarremate/imovel/`: destino dos links de imóvel dos alertas do SóArremate (`?codigo=`), para quem não tem o app.
  E-mails já enviados apontam para cá: não mover nem renomear.
- `.well-known/assetlinks.json`: autoriza o app SóArremate a abrir esses links (Android App Links). Chaves de assinatura
  aceitas: a de upload; falta a da Play.
