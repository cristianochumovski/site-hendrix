# Site Grupo Hendrix

Site institucional da Hendrix Segurança Privada (hendrixseguranca.com.br).
HTML, CSS e JavaScript puros, sem dependências. Publicado pelo GitHub Pages a partir da pasta `docs/`.

## Como editar

1. Textos, serviços, segmentos, telefone, e-mail e WhatsApp ficam em `src/conteudo.py`.
2. Depois de editar, gere as páginas de novo:

   ```
   python3 src/build.py
   ```

3. Confira o resultado abrindo um servidor local: `cd docs && python3 -m http.server` e acesse http://localhost:8000.

Estilos em `docs/assets/css/site.css`, scripts em `docs/assets/js/`, fotos em `docs/assets/img/` e logos em `docs/assets/logo/`.

## Pendências

- **WhatsApp comercial:** preencha `whatsapp` em `src/conteudo.py` (só números, ex.: `5541999999999`). O botão flutuante passa a ser de WhatsApp automaticamente.
- **Formulário de orçamento:** sem `form_endpoint`, o formulário abre um e-mail pronto para o comercial. Para receber os pedidos direto (sem depender do e-mail do visitante), crie um formulário no Formspree ou similar e cole a URL em `form_endpoint`.
- **Depoimentos e logos de clientes:** entram quando houver autorização dos clientes.
- **Domínio:** ver "Publicação" abaixo.

## Publicação (GitHub Pages)

1. Em *Settings → Pages*, escolha *Deploy from a branch*, branch `main`, pasta `/docs`.
2. Para usar o domínio próprio, informe `hendrixseguranca.com.br` em *Custom domain* e aponte o DNS do domínio para o GitHub Pages (registros A para 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 e CNAME `www` para `cristianochumovski.github.io`).

## Imagens

Fotos reais da Hendrix em `docs/assets/img/`. Imagens complementares vêm do Unsplash (licença livre para uso comercial) e são carregadas direto de images.unsplash.com.
