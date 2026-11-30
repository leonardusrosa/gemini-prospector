---
name: website-core-rules
description: HARD RULES obrigatórias para qualquer site, landing page, conceito, redesign ou preview público criado pelo Prospector. Use SEMPRE junto com redesign-premium e qualquer skill que gere UI pública de cliente. Prioriza verdade factual, design específico sem AI-slop, copy natural, CTA disciplinado, imagens semanticamente corretas, fidelidade em fotos de experts, prova social verificável, acessibilidade, performance e SEO adequados ao ambiente.
---

# Website Core Rules

Estas regras são globais e permanentes. Têm precedência sobre `gpt-taste`, `design-taste-frontend`, templates, referências visuais e atalhos de geração.

Aplicam-se a qualquer UI pública criada para cliente ou prospecto. Não se aplicam ao dashboard interno, nomes de arquivo, slugs ou documentação técnica, exceto quando uma regra tratar explicitamente do build/deploy.

## 1. Verdade factual e rastreabilidade vencem o design

Nunca invente, complete ou embeleze como fato informação não sustentada por fonte verificável do lead ou material fornecido pelo usuário.

Inclui:

- citações e depoimentos
- nomes, cargos, credenciais e títulos
- números, percentuais, avaliações e métricas
- certificações, selos, rankings e avaliações
- serviços, especialidades e tecnologias
- endereços, horários e canais de contato
- resultados, promessas, diferenciais e claims
- autoria de frases
- contexto de imagens

Se houver dúvida, não presuma. Remova, reescreva de forma factual ou marque internamente para verificação.

### Quotes, depoimentos e falas

Nunca coloque entre aspas uma frase criada, inferida, embelezada ou parafraseada como se tivesse sido dita por pessoa real.

Uma quote só pode aparecer quando o texto estiver verbatim em fonte verificável do lead ou material fornecido pelo usuário.

- preserve a redação e o sentido dentro das aspas
- preserve atribuição somente se ela existir na fonte
- não invente autor
- mantenha URL/página/arquivo de origem rastreável internamente
- se editar ou condensar, remova as aspas e transforme em prosa factual
- nunca estilize parágrafo comum como quote apenas para preencher espaço

## 2. Cada componente precisa ganhar o direito de existir

Nenhum elemento visual deve existir só para preencher, “dar cara de design” ou imitar template premium.

Teste:

> Se eu remover isto, alguma informação, hierarquia, significado, prova, navegação ou experiência relevante é perdida?

Se não, remova.

Resolva primeiro espaço, grid, alinhamento, contraste, escala, ritmo, hierarquia, tipografia e fotografia. Não conserte composição fraca com ornamentos.

## 3. Anti-AI-slop

### Nunca usar como padrão

- tags, pills, chips, badges ou bubbles decorativos
- traços automáticos antes/depois de eyebrows
- numeração `01 / 02 / 03` sem ordem real
- estrelas sem avaliação real
- selos sem certificação real
- gráficos sem dados
- porcentagens sem fonte
- ícones, círculos ou setas sem semântica
- aspas gigantes sem citação real
- linhas/divisores só porque “faltou design”
- glassmorphism, glow ou gradientes decorativos como fórmula
- bento grid sem necessidade do conteúdo
- sombras em todos os componentes
- cards para todo tipo de informação

“Premium” deve vir de composição, tipografia, fotografia, proporção, detalhe e especificidade.

### Estrutura

Evite repetir seção após seção:

`eyebrow + título + parágrafo + 3 cards`

A estrutura deve nascer do conteúdo. Varie quando isso melhorar leitura: editorial, imagem + texto, galeria, timeline, processo, FAQ, prova, comparativo, case, lista tipográfica ou contato.

A página deve parecer específica daquele lead, com fatos, linguagem, imagens e repertório reais.

## 4. Copy pública

### Sem emoji

Não use emoji em UI pública. Use SVG, ícone vetorial real ou CSS quando houver função semântica.

### Sem travessões

Não use `—` ou `–` em copy pública. Reescreva naturalmente com pontuação comum.

Hífens ortográficos, URLs, classes, slugs, CSS, JS e nomes de arquivo são exceções técnicas.

### PT-BR em sentence case natural

Em PT-BR, títulos, subtítulos, labels, navegação, botões e headings usam sentence case.

Correto:

- `Conheça nossos tratamentos`
- `Agendar avaliação`
- `Falar com a equipe`

Evitar:

- `Conheça Nossos Tratamentos`
- `Agendar Avaliação`

Preserve nomes próprios, marcas, siglas e produtos. Evite frases, headings e CTAs inteiros em ALL CAPS. Microtexto curto pode receber uppercase por CSS somente com justificativa visual clara.

### Navegação neutra de fonte (Source-Neutral Navigation)

Links de navegação no header/navbar NUNCA podem conter nomes de fornecedores ou plataformas de reviews.

- Proibido no menu/navbar: `Google Reviews`, `Google Maps Reviews`, `Facebook Reviews`, `Yelp Reviews`.
- Permitido e recomendado: `Reviews`, `Depoimentos`, `Avaliações`, `O que dizem`, `What People Say`, `Testimonials`.
- A menção explícita e factual à plataforma (ex: "Selected public reviews from the business's Google Maps profile.") pertence estritamente ao interior da seção de reviews.

## 5. CTA

### Hero: exatamente um botão

Todo hero deve conter exatamente um botão CTA no desktop e no mobile.

Não use CTA primário + secundário, dois botões lado a lado, botão outline concorrente ou dois canais de contato como botões do hero.

### Evitar wording repetitivo

Não espalhe o mesmo texto de botão por várias seções.

Mesmo quando vários CTAs levam ao WhatsApp, varie de forma contextual e honesta:

- hero: `Agendar avaliação`
- ortodontia: `Conversar sobre ortodontia`
- bio: `Falar com a equipe`
- dúvidas: `Tirar uma dúvida`
- contato final: `Chamar no WhatsApp`

Não use sinônimos aleatórios e nunca prometa ação diferente do destino real.

## 6. Imagens precisam provar o que a interface diz

Toda imagem de conteúdo deve ser semanticamente compatível com card, título, alt e contexto.

- `Consultório clínico` mostra consultório/sala de atendimento real
- `Central de esterilização` mostra esterilização real
- `Fachada` mostra fachada real

Nunca escolha apenas pelo filename. Faça inspeção visual.

Prioridade:

1. first-party do lead
2. fornecida pelo usuário
3. gerada/stock apenas quando o projeto permitir e sem simular fato real sobre instalações, pessoas ou resultados

O `alt` deve descrever honestamente o que a imagem mostra.

### Google Maps Image Reuse Policy (`GOOGLE_MAPS_IMAGE_REUSE`)

A presença pública de uma foto no perfil do Google Maps NÃO concede direitos automáticos de re-hospedagem comercial.

Status `GOOGLE_MAPS_IMAGE_REUSE: PASS` ocorre estritamente quando:

1. `CLIENT_OWNED`: A foto pertence ao negócio/cliente E o cliente autoriza o uso no site.
2. `GOOGLE_EMBED`: A imagem/conteúdo é exibida através de mecanismo autorizado e embeddable do Google Maps (ex.: iframe oficial de mapa/localização) com a devida atribuição da plataforma.
3. `EXPLICIT_PERMISSION`: O fotógrafo original / detentor dos direitos concedeu permissão expressa documentada.

Caso contrário:
- `IDENTITY_PROVENANCE: PASS` é possível (a foto serve internamente como evidência de identidade, fachada ou instalações).
- `LOCAL_REHOST_RIGHTS: UNCONFIRMED` (é proibido baixar, fazer vendor local para `assets/` e servir como asset estático de produção).

## 7. Hero com foto real de expert

Quando houver foto real utilizável do profissional, ela é a fonte de identidade. Preserve rosto, expressão, identidade, pose, roupa, cabelo, textura de pele e proporções.

Proibido:

- beauty filter
- smoothing artificial
- rejuvenescimento
- troca de roupa não solicitada
- mudança de expressão/pose sem necessidade aprovada
- reconstrução facial que altere identidade
- extensão de fundo que invente diplomas, logos, equipamentos, instalações ou arquitetura como se fossem reais

Se não existir uma foto-fonte utilizável, não invente uma suposta foto real do expert.

### Desktop: asset ultrawide dedicado é regra

Para hero desktop full-width com expert, gere/use **um asset ultrawide dedicado**, não apenas uma imagem 16:9 reaproveitada.

Direção padrão:

- proporção alvo aproximadamente 2:1 a 2.4:1 ou mais larga conforme o layout, equivalente a uma composição 21:9-ish quando útil
- expert no lado oposto ao bloco principal de texto, normalmente à direita
- espaço negativo real e suficiente para headline, supporting copy e CTA
- expert preservado inteiro na região visual importante, sem corte arbitrário por responsividade
- composição deve continuar funcional em telas desktop largas e ultrawide

16:9 só é aceitável quando o hero não é realmente full-width/ultrawide ou quando há limitação factual/técnica da imagem-fonte. Não trate 16:9 como default para hero desktop com expert.

### Overlay de contraste

Overlay/gradiente é permitido quando tiver função de legibilidade.

- área do texto pode ser sólida/mais opaca
- transição começa perto do centro conforme a composição
- overlay deve desaparecer antes de chegar ao expert
- nunca lavar rosto, pele, cabelo ou roupa
- sem névoa, haze, wash ou aspecto artificial

Este gradiente funcional não viola a regra anti-gradiente decorativo.

### Contraste do texto de apoio no hero

Supporting copy, subheading, trust facts, bullets e seus ícones são conteúdo essencial da primeira dobra. Eles podem ter hierarquia menor que o headline, mas **não podem parecer desabilitados, lavados ou excessivamente opacos contra o fundo**.

- prefira cor sólida com contraste suficiente em vez de reduzir `opacity` do texto
- não use cinza claro/translúcido sobre fundo cinza, bege ou gradiente de luminância semelhante
- mire WCAG AA no texto efetivamente renderizado: normalmente pelo menos 4.5:1 para texto comum e 3:1 para texto grande
- valide o contraste no pior ponto real do background e não apenas contra a cor CSS nominal
- bullets, checkmarks e ícones que carregam significado também precisam permanecer claramente visíveis
- se o background fotográfico/gradiente comprometer leitura, fortaleça a cor do texto e/ou o overlay na área de copy
- ao fortalecer o overlay, preserve a regra anterior: ele deve desaparecer antes de alcançar o expert e não pode lavar a pessoa
- não sacrifique legibilidade apenas para manter uma estética `muted`

Hierarquia esperada:

1. headline = maior destaque
2. supporting copy/subheading = claramente legível, um nível abaixo
3. trust facts/bullets = discretos, mas ainda imediatamente legíveis

A revisão deve ser visual em desktop e mobile e, quando possível, acompanhada de medição de contraste sobre a composição final.

### Mobile: composição própria

Use asset/crop mobile dedicado quando necessário.

- composição vertical apropriada
- expert central ou levemente acima do centro conforme o layout
- preserve anatomia e proporções
- evite cortes ruins em cabeça, pescoço, articulações e mãos
- reserve espaço real para texto sem cobrir o rosto
- não use simples crop automático do desktop se isso degradar a composição

### 7.1 Hero Copy Density & De-Duplication (Obrigatório)

Leia e obedeça `../hero-copy-density/SKILL.md`.
Todo hero público deve estruturar sua mensagem em até 5 camadas fáticas limpas:
1. `EYEBROW`: identificador geográfico/serviço (opcional, 1 linha)
2. `HEADLINE`: proposta primária de valor/serviço (1 dominante)
3. `SUPPORTING COPY`: expansão factual concisa (máximo 1 frase curta, <= 18 palavras)
4. `CTA`: ação primária disciplinada (exatamente 1 botão/link)
5. `TRUST METADATA`: máxima 1 linha editorial compacta (ex.: `★ 4.9 / 268 Reviews`)

**HARD RULE DE-DUPLICAÇÃO:** O mesmo fato material (localização, nota média, contagem de reviews, telefone ou ação) NUNCA pode ser repetido entre as camadas do hero. Se a nota e reviews estão no trust metadata, NÃO repita no supporting copy. Se a cidade está no eyebrow, NÃO repita no supporting copy. Se o telefone está no CTA, NÃO repita no supporting copy. Proibido transformar o hero em resumo de depoimentos, catálogo de serviços ou sobre nós.

## 8. Google Reviews como prova social

Sempre que houver avaliações positivas **reais e verificáveis** no Google Business Profile correto do lead, incorpore prova social baseada nessas avaliações no site.

### Regra canônica para conceitos de primeira versão de negócios locais:

A. **VERIFIED_STRONG**:
- aggregate verificado + reviews textuais verificados suficientes (>= 3).
- Seção de reviews: OBRIGATÓRIA (`reviewSectionRequired: true`, `reviewSectionRendered: true`).
- Apresentação: carrossel ou masonry com aggregate real + textos verificados exclusivos.

B. **VERIFIED_AGGREGATE_ONLY**:
- aggregate verificado existe, mas evidência textual é insuficiente (< 3 ou 0 textos utilizáveis).
- Seção de reviews: OBRIGATÓRIA (`reviewSectionRequired: true`, `reviewSectionRendered: true`).
- Apresentação: bloco editorial somente com aggregate (nota média e total de avaliações públicas), SEM cards de depoimentos inventados e SEM carrossel vazio.

C. **NO_USABLE_REVIEWS** com perfil verificado tendo `ratingCount > 0` e aggregate verificado:
- Seção de reviews: OBRIGATÓRIA (`reviewSectionRequired: true`, `reviewSectionRendered: true`).
- Apresentação: somente aggregate, sem texto falso.

D. **Perfil verificado com exatamente 0 ratings e 0 reviews**:
- Seção de reviews pode ser omitida.
- Estado explícito `NO_USABLE_REVIEWS` (`ratingCount: 0`, `usableTextReviews: 0`) deve ser registrado no manifesto e design-read.

E. **PROFILE_CONFLICT**:
- Conflito de identidade bloqueia o gate Core QA (`google_reviews_no_conflict` FAIL).

> **HARD RULE**: Um perfil verificado com >= 1 avaliação pública NUNCA pode sumir da primeira versão apenas porque reviews textuais não estão disponíveis.

### Apresentação de seção aggregate-only (quando há nota, mas não há textos de review):

Quando apenas o aggregate estiver disponível:
- Título da seção: `Avaliações de pacientes` (ou equivalente natural contextual ao nicho).
- Conteúdo: nota média verificada (ex: `5,0`) + contagem pública verificada (ex: `1 avaliação` ou `2 avaliações`, com concordância em PT-BR).
- Sem aspas decorativas ou inventadas.
- Sem nomes inventados de pacientes/revisores.
- Sem datas ou comentários fabricados.
- Sem carrossel vazio.
- Indicador de proveniência discreto e sutil, respeitando a neutralidade de marca (sem simular widget oficial do Google).

### Apresentação quando há textos verificados suficientes (>= 3):

- Carrossel ou masonry de avaliações reais.
- Prefira avaliações positivas específicas e relevantes.
- Use somente reviews do perfil correto.
- Preserve texto fiel quando apresentado entre aspas.
- Não invente nome, nota, data ou número de reviews.

## 9. Estatísticas

Não crie faixa de números automaticamente.

Uma métrica só entra quando for verificável, tiver contexto, ajudar a provar algo relevante e apoiar decisão do usuário.

Sem porcentagem inventada, número sem fonte ou stats strip de preenchimento.

## 10. Performance

### Imagens

- raster moderno e otimizado, preferindo WebP/AVIF
- hero crítico sem lazy load
- prioridade alta apenas para a principal imagem crítica quando aplicável
- imagens abaixo da dobra com lazy load quando apropriado
- `width`/`height` ou `aspect-ratio` para evitar CLS
- não sirva imagem muito maior que o necessário
- preserve masters/originais fora do bundle público quando úteis como evidência

### Fontes

- preferir no máximo 2 famílias
- carregar apenas pesos usados
- WOFF2 + `font-display: swap` quando self-hosted

### Scripts/motion

- terceiros com `async`/`defer` quando compatível
- remover bibliotecas não utilizadas
- biblioteca de animação só quando interação/scroll justificar
- respeitar `prefers-reduced-motion`
- não deixar runtime de animação serializado no HTML publicado

Não prometa PageSpeed/Lighthouse 95+ sem medir. Reporte resultado real.

## 11. Acessibilidade

- `<html lang>` correto
- alt factual em imagem de conteúdo
- imagem decorativa com alt vazio quando apropriado
- contraste visando WCAG AA
- headings em hierarquia coerente
- foco de teclado visível
- links/botões com texto ou `aria-label`
- `button` para ação, `a` para navegação
- informação essencial não depende só de cor, hover ou animação

## 12. SEO e metadata

Adapte ao estágio do projeto.

### Produção final

Quando houver URL/domínio final real:

- title conciso e descritivo
- meta description útil
- canonical absoluto correto
- robots coerente
- Open Graph/social metadata apropriados
- JSON-LD somente com fatos verificados
- favicons/theme-color quando houver identidade aprovada

### Preview/prospecção

- prefira `noindex, nofollow` quando aplicável
- não invente canonical de domínio final
- não publique schema com dados não verificados
- não simule autoria, domínio ou propriedade definitiva do cliente

## 13. Segurança e best practices

Antes de publicar:

- HTTPS
- `target="_blank"` com `rel="noopener noreferrer"`
- zero erros relevantes de console/network
- nenhum segredo/token/chave no HTML público
- nenhuma URL local, UI de editor/debug ou endpoint administrativo publicado

## 14. Hero específico e Universal Media Plane (V3.2)

Hero começa com composição e tipografia, não uma coleção de ornaments.

Acima do headline, prefira nada. Se uma eyebrow for realmente necessária, use texto puro e discreto, sem capsule, badge, chip, emoji ou traço automático.

Evite:

`[ pill ]`
`Headline`
`Supporting copy`
`[ trust chips ]`
`[ CTA primário ] [ CTA secundário ]`

Trust facts, quando necessários, devem ser integrados editorialmente.

### Regra Universal do Plano de Mídia Full-Width (heroMediaPolicyVersion >= 1)

Todo hero sob a política V3.2+ deve ter seu **plano de mídia visual em largura total**:

- Desktop: largura visual do plano de mídia >= 98% da largura da viewport/hero container.
- Mobile: largura visual do plano de mídia >= 98% da viewport.
- Estrutura derivada no DOM deve ser `FULL_BLEED` ou `LAYERED`. Estrutura derivada `SPLIT` é estritamente proibida e causa reprovação automática.
- Padrões proibidos: coluna de texto ao lado de card de imagem emoldurada (`text | framed-image`), `portrait-card`, vídeo encaixotado ou painel visual inserido como card.
- O texto da copy pode aparecer sobreposto à mídia (com overlay funcional de contraste), ao lado do sujeito no mesmo plano de mídia, na porção inferior, ou em camadas assimétricas. Mas a mídia visual é o próprio plano do hero.

### Prioridade de Tipo de Mídia

1. **Expert real existe e verificado:** preferir IMAGEM REAL DO EXPERT (composição dedicada ultrawide no desktop e crop próprio no mobile), a menos que haja vídeo first-party verificado de alta qualidade e o GPT-Taste o julgue superior.
2. **Sem expert verificado:** preferir VÍDEO. Ordem estrita de fontes:
   1. vídeo first-party verificado do negócio;
   2. vídeo já empacotado no hero/template selecionado da Aura;
   3. vídeo do catálogo Aura Assets;
   4. outro vídeo licenciado comercialmente;
   5. imagem first-party verificada;
   6. imagem empacotada no template selecionado;
   7. imagem do catálogo Aura Assets;
   8. outra imagem licenciada;
   9. mídia gerada (último recurso).

Se o GPT-Taste selecionar um hero da Aura cujo vídeo empacotado seja integral à composição: **mantenha o hero e a mídia como uma única unidade de design**. Nunca troque um vídeo integrado forte por imagem genérica de stock.

### Invariantes Técnicos de Hero em Vídeo

- Atributos obrigatórios na tag `<video>` decorativa: `autoplay`, `muted`, `playsinline`, `loop` (quando atmosférico) e `poster`.
- Proibido qualquer atributo de `controls` ou dependência de áudio.
- Poster obrigatório: deve manter a mesma composição visual do vídeo.
- `prefers-reduced-motion: reduce`: VÍDEO DESATIVADO, POSTER ATIVADO (via CSS/JS).
- Conexão lenta / Save-Data: preferir poster estático.
- Fallback No-JS: poster deve renderizar normalmente.
- Mobile: vídeo permitido quando performático; caso contrário, poster; mas o hero **nunca** cai para layout split/emoldurado.
- Performance: sem CLS, sem overflow horizontal, copy legível imediatamente, poster otimizado em WebP/AVIF.

### Vendorização Local Obrigatória

- Em produção final, **ZERO dependência de CDN da Aura**.
- Todos os assets devem ser copiados e servidos localmente na pasta `assets/` do site (ex: `assets/hero-video.mp4`, `assets/hero-poster.webp`).
- URLs externas de CDN em tags `<video>` ou `<img>` finais reprovam o gate estático.

## 15. QA obrigatório antes de Screenshot Review e deploy

```text
SITE CORE RULE QA

SOURCE TRUTH
Invented facts/metrics/credentials: NONE
Invented quotes/testimonials/attributions: NONE
All retained quotes traceable to verified source: PASS
Image semantics match section/card labels: PASS
Image source/provenance appropriate: PASS

HERO MEDIA PLANE & UNIVERSAL FULL-WIDTH (V3.2)
heroMediaPolicyVersion declared (1 for new/regenerated): PASS
Universal full-width media plane desktop (>= 98%): PASS
Universal full-width media plane mobile (>= 98%): PASS
Derived DOM hero structure is FULL_BLEED or LAYERED (never SPLIT): PASS
Forbidden default split/framed-image layout: NONE
If video hero: autoplay muted playsinline poster: PASS
If video hero: no controls, no audio dependency: PASS
If video hero: reduced-motion fallback to full-width poster: PASS
If video hero: no-JS fallback renders poster: PASS
Hero media vendored locally (zero external Aura CDN URLs): PASS
Media provenance verified with confirmed commercial use: PASS

SOURCE-NEUTRAL NAVIGATION
Navbar contains vendor names (e.g. Google Reviews): NONE
Navbar links use generic semantic labels (Reviews, Testimonials): PASS

EXPERT HERO
Real expert source image verified when applicable: PASS
Desktop expert hero uses dedicated ultrawide composition: PASS
Desktop text safe area: PASS
Expert identity/face/pose/clothing fidelity: PASS
Overlay does not wash over expert: PASS
Hero supporting copy contrast: PASS
Hero trust facts/bullets contrast: PASS
Hero text/icons meet WCAG AA target against rendered background: PASS
Generated background adds no false factual context: PASS
Mobile composition/crop intentional and anatomically natural: PASS

GOOGLE REVIEWS
Verified Google reviews available: YES/NO
If YES, positive review proof incorporated: PASS
If multiple suitable reviews, carousel present: PASS
Reviewer text/identity/rating/date not fabricated: PASS
Aggregate rating/count, if shown, verified: PASS
Review carousel accessible and reduced-motion safe: PASS

ANTI-SLOP
Decorative pills/tags/chips/badges: NONE
Decorative eyebrow strokes without rationale: NONE
Decorative numbering without sequence meaning: NONE
Fake quote styling: NONE
Unsourced/weak stats strip: NONE
Meaningless icons/seals/stars/graphs: NONE
Repeated section template pattern: NONE or JUSTIFIED
Generic premium effects: NONE or BRAND-JUSTIFIED
Removable elements without information/hierarchy loss: NONE

COPY / CTA
Emoji in public UI: NONE
Visible em dash: NONE
Visible en dash used as punctuation: NONE
PT-BR sentence case: PASS
Unjustified Title Case in PT-BR: NONE
Unjustified ALL CAPS phrases/headings: NONE
Hero CTA buttons desktop: EXACTLY 1
Hero CTA buttons mobile: EXACTLY 1
Repeated CTA wording across distinct sections: NONE or JUSTIFIED
CTA wording matches context and destination: PASS

HERO VISUAL & EXPERT TEMPLATE
Hero visual present in first version (no text-only/gradient-only hero): PASS
Hero visual source: REAL_EXPERT | CANONICAL_TEMPLATE | CONTEXTUAL_ILLUSTRATIVE | VIDEO
If template: templateId valid in canonical manifest: PASS
If template: representsActualExpert=false, representsActualBusiness=false: PASS
If template: data-image-context="illustrative" on element: PASS
Desktop ultrawide asset present and truthful: PASS
Mobile asset present and truthful: PASS

GOOGLE REVIEWS PROOF
Google reviews check completed in first version: PASS
Google reviews state: VERIFIED_STRONG | VERIFIED_AGGREGATE_ONLY | NO_USABLE_REVIEWS | PROFILE_CONFLICT
Review section required: YES / NO
Review section rendered: YES / NO

LOCATION & MAP PREVIEW
Verified customer-facing physical address: YES/NO
If YES, embedded Google Maps iframe present: PASS (FAIL if missing without explicit user override)
Map iframe has responsive height, loading=lazy, meaningful title: PASS
External Google Maps link retained: PASS

SOCIAL & CONTACT AFFORDANCES
WhatsApp affordance present when verified: PASS
WhatsApp destination matches verified record exactly: PASS
Instagram affordance present in UI: PASS
If Instagram unverified, rendered as mockup-only/disabled (no fake URL/profile): PASS
Fake social URLs/destinations: NONE

MOTION & BEHAVIOR
Motion pass completed (default > 0 for prospect concepts): PASS
Header scroll state transition: PASS
At least 2 section reveal groups: PASS
prefers-reduced-motion respected: PASS
Content fully visible if JS disabled: PASS

ACCESSIBILITY
html lang: PASS
Content image alt text truthful: PASS
Heading hierarchy: PASS
Interactive labels/aria: PASS
Keyboard focus: PASS
Contrast AA target: PASS

PERFORMANCE
Hero critical image lazy-loaded: NO
Below-fold images lazy-loaded where appropriate: PASS
Image dimensions/aspect-ratio prevent CLS: PASS
Modern optimized raster delivery: PASS
Fonts limited/optimized: PASS
Blocking/unused scripts: NONE
prefers-reduced-motion respected: PASS

SEO / SECURITY
Indexing policy matches environment: PASS
Canonical matches real environment or omitted intentionally: PASS
Metadata/OG appropriate to environment: PASS
Schema uses verified facts only: PASS
HTTPS: PASS
Target blank rel security: PASS
Console/network errors: NONE
Secrets/editor/debug/local URLs in public build: NONE
```

Além do checklist:

1. buscar `—`, `–` e Unicode emoji em copy visível
2. listar CTAs e comparar wording/destino
3. listar quotes/depoimentos e fonte
4. revisar visualmente imagens contra labels
5. verificar reviews Google e sua proveniência quando disponíveis
6. revisar screenshots desktop/mobile procurando AI-slop
7. medir/revisar contraste do supporting copy, bullets/trust facts e ícones do hero contra o background final
8. não marcar Performance/SEO como PASS sem verificar o build real

## 16. Precedência

Se outra skill, template ou referência sugerir fabricação factual, pills/chips/badges, emoji, travessões, múltiplos CTAs no hero, CTA repetitivo, Title Case inglês em PT-BR, quote inventada, imagem semanticamente errada, stats sem fonte, hero desktop 16:9 genérico quando deveria ser ultrawide, review fabricada ou texto de apoio do hero com contraste insuficiente, esta skill vence.

Só altere estas regras se o usuário pedir explicitamente uma exceção para um site específico.

## Client CMS — repeatable collections for editable sites

Every website delivered to a paying client must remain compatible with the
existing AutoCORA Client CMS, and an actual authenticated tenant must be
provisioned. A static HTML page on its own is not the client admin panel.

For NEW HTML sites with **source-verified repeated content**, annotate the
static containers and direct children so the authenticated CMS offers
add/duplicate, remove and reorder actions without regenerating the design:

```html
<div class="menu-grid" data-pe-collection="menu">
  <article class="menu-card" data-pe-item>
    <img src="assets/verified-menu-photo.webp" alt="Verified menu item">
    <h3>Item name from the real menu</h3>
    <p>Verified description and price only</p>
  </article>
</div>
```

Supported collection values:
- `menu`: restaurant, pizzeria or cafe dishes and products;
- `gallery`: verified photos where the use context permits;
- `services`: restaurant offerings and clinic/dental services;
- `team`: verified named people/roles only;
- `pricing`: current verified prices only.

Rules:
- Every `data-pe-item` must be a **direct child** of a
  `data-pe-collection` container. Prefer static semantic
  HTML and CSS classes, not hydration/JS-rendered lists or ID-specific CSS.
- The CMS duplicates the selected item's design and the client edits its
  real text/photos/links. This is not a structured inventory database.
- A collection needs at least one valid item and may have up to 40.
- Do not fabricate real menu items, staff, prices, clinic procedures,
  credentials, patient images, ratings or reviews to fill a collection.
  Missing real data means omit that component or hold for verification.
- Do not assign global shared `data-pe-field` sync keys to
  unique per-card fields. Clones deliberately discard these sync keys.
- The editor UI is injected only into authenticated CMS frames, not
  the public site source. Preserve the collection markers through
  clean HTML save/draft/publish/rollback.
- Owner-only imagery with unconfirmed rights must stay in an actually
  access-protected preview. Do not mirror it into public site assets.
- Admin-panel provisioning and authenticated edit -> Preview -> draft ->
  publish -> rollback tests are mandatory before final client handoff.
  Passes from structural static checks alone are insufficient.

Implementation: dashboard Client CMS PR #40 (merged to main, live)
https://github.com/leonardusrosa/prospector-dashboard/pull/40
Contract: dashboard docs/client-cms-collections.md

The CMS editor is already deployed on the main CRM and has been
staging-tested with real Supabase + authenticated Chromium. For each NEW
site, a separately provisioned tenant and runtime edit/publish/rollback
test are still mandatory.

**Required Engine C handoff:** after generating static HTML with stable
unique IDs on verified collection container/cards, run the source-hash-
bound `prospector-de-sites/automation/cms_collections_handoff.py` tool
with an independently reviewed collection plan to mark them. The
`CLIENT_CMS_COMPATIBILITY` QA stage requires the immutable research SHA,
unannotated HTML SHA, collection plan SHA, and deterministic annotated
HTML SHA. Full contract:
`docs/engine-c-cms-collection-handoff.md`.


## Full-viewport hero motion (mandatory)

Every new website for **every niche** must have a fullscreen, immersive,
muted autoplay video hero with a separately composed **desktop landscape**
and **mobile portrait** variant. The page must still be readable and
usable on a poster for `prefers-reduced-motion`, blocked autoplay,
data-saver or slow network. Do not burn credits or generate a video
until the independent design direction has been chosen.

Use the owner's signed-in Google Flow browser account(s) via authorized
Remote Desktop profiles, not scraped cookies or stored passwords.
Four stills (desktop/mobile first/last frames), two videos (5-10s),
two retries maximum in the standard budget. Check the currently displayed
model, per-generation credit cost and available balance *before* every
spend. Two account aliases may be used for normal balance management,
not bypassing an account restriction or exceeding provider limits.

A hero-motion stage after design direction and before implementation
must independently verify both videos, negative space for title/subtitle/
CTA, visual identity, premium motion, safe loop OR stable end-frame freeze,
browser playback, posters, reduced-motion behavior, and full viewport.
Dramatic reveals and ingredient explosions are allowed when tasteful;
do not whitelist a limited set of effects. Lead photos are optional;
use them when they genuinely improve the concept. Never invent a real
doctor, team member, patient, menu dish or service claim.

**MANUAL HUMAN APPROVAL is mandatory** for v1 and is verified separately
from the generator's output. Automatically scored hero selection may be
introduced later only through an explicitly authorized policy change.
A missing approval receipt blocks production site implementation.
Exact constraints: `docs/flow-hero-motion-contract.md`.

## Restaurant menu is an ON-PAGE primary section

For a restaurant, pizzeria or cafe with an authentic verified menu,
the site must display the **source-grounded menu on its own page**,
organized into categories (signature dishes, build-your-own, sides,
toppings, beverages, etc. only as supported by the source).
Preserve each available item name, description, and displayed price
when source provides them. An unknown price should be shown as
unavailable/ask restaurant, not invented. The official ordering/booking
destination can remain a clearly labelled secondary action but must
NOT replace the embedded menu with a redirect. Menus must be readable
on mobile, with appropriately marked `data-pe-collection="menu"`
and direct-child `data-pe-item` cards so clients can edit dishes
after handoff. Do not copy menu from an unrelated restaurant or
fabricate extra items. Verify the menu's source and retrieval date,
note possible price changes, and do not imply the website concept
is approved by the business.

Use `menu_catalog_gate.py` with a screenshot-backed, hash-pinned
menu catalog plan; block the final CMS stage if a verified
restaurant menu is absent from the generated page or replaced
solely by an outbound menu/ordering link.

### Required shot direction (owner feedback, Nov 23)

Write concrete physical instructions, not aesthetic filler: no cinematic, premium, stunning, tasteful or similar generic wording in Flow prompts. Specify camera setup, independently composed endpoints, continuous timed camera and subject actions covering the entire clip, protected text areas, continuity and shot-specific exclusions. Compile the video prompt from the structured motionDirection using hero_motion_direction.py. Reserve settling for at most the final second; intentional fixed camera is allowed if subject action supplies motion. Endpoints must visibly support the intended action. No effect whitelist: effects must be deliberate, physically plausible and brand-specific. Review actual playback through the full duration and reject early stops, unplanned effects and failure to follow the directed movement, regardless of technical QA. For food, explicitly exclude flames on or touching food unless the specific cooking action requires them. Do not regenerate rejected assets without recording a new candidate and the applicable generation budget.


### Flow execution policy (November 24, 2026)

Headless Flow generation is suspended for all account aliases. Following an unusual-activity warning and an unrelated or potentially related subscription entitlement change, automated Flow submissions are also paused pending clarification. Use only a normal visible browser with human-operated generation when the provider allows access; no automated clicks, stealth changes, account rotation or retries to work around restrictions. Keep the owner's desktop undisturbed: the owner opens the dedicated browser and submits the request. The engine may prepare prompts, frame assets, local QA and ledger records offline. Do not resume automated submissions until provider restrictions are resolved and the owner authorizes a permitted workflow. The V4 request remains unreconciled; no repeat until verified. Ordinary headless website QA is unaffected.


### Motion brief v2 and provider policy (November 27, 2026)

Use motionDirection version 2 for new candidates; version 1 remains readable and validates with its original compiler for existing signed artifacts. The v2 internal brief retains cameraSetup, startComposition, endComposition, protectedTextArea and forbiddenEffects, and adds product_lock, physical_continuity, camera_choreography, temporal_sequence (the timed camera/action/phase list replacing beats) and end_state. physical_continuity replaces continuity. State exactly what remains invariant and what moves, including realistic contact, gravity and shape where relevant. The timed sequence must cover the clip, without premature settling. First and last frame descriptions and camera setup remain in the internal brief; compile only the motion, invariants, timing, exclusions, text-safe region and final state into the Flow execution prompt. The 180-word ceiling is an internal experimental guardrail, not a Google limit. Do not re-describe the reference image unnecessarily. QA remains independent; neither prompt structure nor syntactic validation proves physical plausibility or endpoint adherence.

Reference inspiration: https://www.threads.com/@arnoldalvaro/post/DgP6ShKjzNp (public reply describes ordered actions, settling and realistic physical behavior; parent thread and resulting video not verified). Google image-to-video prompting guidance: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice

Image creation: ChatGPT Image Generation or permitted human-operated visible Google Flow. Video: human-operated visible Google Flow remains the default; local ComfyUI, Comfy Cloud and fal benchmarks are paused. No new generation, provider charge, automatic browser submission or account rotation is authorized by this compiler. V4 charge reconciliation and the November 24 restrictions remain binding. Preserve rejected assets and ledger evidence; do not overwrite prior plan or approval hashes. Ordinary headless website QA is unaffected.


### Creative payoff and human-free scene policy (November 27, 2026)

For new hero candidates, use motionDirection version 3. In addition to v2 fields, require a motion_payoff with kind and concrete description: viewpoint_change, physical_action, assembly, environment_progression, time_progression, controlled_effect, or scale_only_fallback (requires a specific fallbackReason). Prefer genuinely distinct start/end compositions with meaningful spatial, physical or temporal progression; a crop or digital zoom is a fallback, not the default. Camera trajectories must match the real endpoint geometry. Strong effects are allowed when deliberate, niche-specific and physically coherent.

Default scene_population is human_free. Both still frames and the full video must exclude people, hands, limbs, silhouettes and human reflections. Reject unexpected human appearances, even briefly. A human_exception is allowed only for an exceptional concept where a specific person/action is materially necessary, such as an expert demonstration; record its reason and role and obtain explicit owner approval BEFORE generation. Do not treat a compiler field or ordinary post-generation approval as that authorization. Avoid invented real staff/client identities. The compiler adds the relevant population instruction; independent image/playback QA is still required. Legacy v1/v2 prompt hashes remain unchanged. No media generation or spend authorized by this policy.


### Flow-only matched imagery (November 27, 2026)

This supersedes the earlier still-image provider rule for matched hero frames. New candidates use motionDirection version 4 and frameRouting exactly {"provider":"google-flow","mode":"reference_linked_pair","endUsesStartReference":true,"standaloneFramesRequired":true}. GPT plans shot direction and may create independent reference imagery, but all matched first/last images and any generated storyboard must be produced in Google Flow by the human operator in a normal visible browser. Generate each native-aspect start image, then use it as an image reference for its matching end. Do not create a collage or annotated storyboard as a video endpoint. Storyboards are optional planning artifacts, not substitutes for four separate clean endpoint files; any extra generation needs a ledger entry and available budget, not a silent additional request. Preserve source/reference IDs and screenshots, output hashes and the original ledger ordering. Verify Flow's actual available image-reference feature before execution; stop if unavailable.

V4 delivery binds each frame and video to its latest successful Flow ledger download hash. Independent reviewer must attest flowPairReferenceVerified, standaloneFramesVerified, meaningfulMotionPayoffVerified, and scenePopulationVerified. These are reviewer attestations, not automatic image analysis or cryptographic provider proof. V1-V3 plans remain backward compatible. No provider automation or new submission is authorized; reconcile the outstanding V4 generation from the prior pilot before further requests. The manual-only policy and no-account-rotation restriction remain binding.


### Attention-first motion direction (November 27, 2026)

New candidates use motionDirection version 5, inheriting Flow-only matched frames and human-free defaults. Every concept must have an opening hook, a signature visual event, intentional rhythm and a niche-specific rationale. Store these as attention_direction.opening_hook, signature_event, rhythm, niche_fit and technique. Design the endpoints around that event; do not merely animate an arbitrary photo. Catch attention early, deliver a visible payoff, and preserve CTA legibility. A technically smooth clip that resembles routine phone footage is not enough. Use acceleration/deceleration, stabilized speed-ramped arcs, precise macro reveals, coordinated assembly, intentional environmental progression, or a novel brand-relevant technique. No technique whitelist and no mandatory fast motion for calm niches; rhythm can be deliberate and restrained if the visual event is distinctive. Simple scaling, ordinary steady pans/orbits and handheld motion alone are rejected for new V5 candidates. Avoid generic aesthetic adjectives in execution prompts; describe the actual motion and timing. The existing 180-word guardrail applies.

Independent playback QA must positively attest openingHookVerified, signatureEventVerified, intentionalRhythmVerified and advertisingGradeMotionVerified, in addition to existing identity, population, text-safety and motion checks. These are human/reviewer judgments, not an automated measure of visual appeal. If rhythm alone is weak, consider deterministic offline retiming of an already valid clip without new generation; retain the original, record edit/provenance and re-run full QA and approval against the final asset. Retiming must not conceal content/geometry defects or bypass the ledger. Legacy plans remain verifiable. No new media submissions or charges authorized by this policy.


### Minimum creative intensity: assembly-equivalent (November 27, 2026)

For new candidates, motionDirection version 6 inherits V5 and requires intensity_direction.event_kind, initial_state, intermediate_event, final_state and assembly_equivalent_rationale. The benchmark is the visual impact of a pizza being assembled from its substantial ingredients, not seasoning falling onto a finished pizza. Every niche must offer a comparably substantial visual event: meaningful assembly, product or material transformation, environmental transition, spatial reveal, or another brand-specific event of equivalent impact. The event need not be fast, loud or literally assembly. Merely moving a camera, speed ramping a static product, sprinkling decorative particles, adding steam, or sweeping light is insufficient by itself. Effects and camera rhythm support the core event; they do not replace it. Design the storyboard around recognizable initial, intermediate and resolved states. Keep factual/brand accuracy, readable text-safe space, believable physical continuity, and the human-free default. Do not present illustrative transformations as actual clinical outcomes or verified business premises.

Independent visual QA must positively attest assemblyEquivalentIntensityVerified and substantiveVisualProgressionVerified in addition to V5 criteria. Schema validation and attestations are not automated measurement of visual impact; reviewers must reject weak footage even when technically flawless. Existing V1-V5 artifacts remain verifiable. This change sets the creative bar and does not implement a new storyboard-to-video ledger route or authorize any media submission or spend. Matched images and any storyboard are generated only through permitted human-operated visible Flow.

### Storyboard pilot findings and motivated transitions (November 27, 2026)

Experimental mobile storyboard-to-video tests showed that substantial cheese and pepperoni assembly is more engaging than seasoning alone. Generic baking crossfades produced ghosting; radiant-heat wording produced flames apparently touching food; a foreground flame wipe produced a stronger final reveal in sampled frames. Require motivated transitions through physical action, intentional foreground occlusion, spatial movement or environmental progression, not generic dissolves or opacity morphs. Foreground effects must not appear to burn the food. Preserve readable text and CTA throughout.

Brand QA: existing Feral Pizza pilot copy describes thin crispy sourdough pies, while the experiment depicts thick Detroit-style pizza. These clips are creative benchmarks, not verified business imagery. Verify actual product type, geometry, ingredients and source imagery before client-facing generation. A consistent storyboard is not proof of factual accuracy. Preserve originals and provenance for optimized derivatives. Do not replace the existing preview or publish this candidate. Browser seek-based overlay QA was inconclusive; actual playback and contrast remain unverified. Storyboard ledger integration remains pending. No additional generation or spend authorized.


### Storyboard-first execution route V7

For new storyboard-first candidates, both independent viewport variants use motionDirection.version=7, frameRouting={"provider":"google-flow","mode":"storyboard_ingredient","panelCount":4,"fullScreenOutput":true}, firstAndLastFrameRequired=false, storyboardPrompt and four ordered storyboardPanels. Keep start/end composition descriptions for planning, not separate provider requests. Require motivated_transition, assembly-equivalent intensity, attention-first direction and human-free defaults. The execution prompt directs one full-screen output, not a grid. Keep the actual visible Flow model/mode/cost subject to operator verification.

V7 budget: plannedFrames=0, plannedStoryboards=2, plannedVideos=2, maxRetries=2, maxGenerations=6; no extra generation outside the ledger. Use one Flow storyboard per viewport and one video from each exact storyboard. Flow steps: desktop_storyboard, mobile_storyboard, desktop_video, mobile_video. A retry consumes the same shared two-request allowance. Reject mixed V7/legacy routes. Preserve V1-V6 compatibility. Source reference files in subject.sourceReferences must have exact path/SHA-256 and be present in the immutable research asset manifest at the stage gate. Verify the actual product type and visual identity before generation.

For the trusted human operator only: initialize the offline ledger with prior-request reconciliation evidence, then reserve and save each request with exact observed account, model, quote, balance and reference-selection evidence. For a storyboard, reference hashes must equal the planned source refs; for a video, the reference hash must equal its latest successful storyboard download. Same account for each storyboard/video pair. Capture actual UI evidence and reconcile before continuing. Pending/unknown requests block further submissions. The evidence file requirement is not an automated proof of reconciliation; the operator must actually verify the prior unresolved charge and restrictions. Never use account switching or automation to bypass restrictions. No new jobs have been reserved or sent by this implementation.

Use delivery_inputs to export the two original storyboard sheets, two exact provider video artifacts and credit ledger. Use hero_storyboard.extract_video_frames to decode the first and last video frames into standalone PNGs without provider spend, retaining the existing poster interface. Bind all four decoded posters to the exact delivered videos, with re-extraction verification at delivery gate. The ledger replays all reservations and reconciliations against evidence hashes and dependencies. The delivery and final approval gates still require genuine independent playback/browser QA, including storyboardReferenceVerified, storyboardSequenceVerified, sourceProductIdentityVerified, motivatedTransitionVerified, noGridArtifacts, meaningfulMotionPayoffVerified, scenePopulationVerified and V5/V6 checks. These are reviewer attestations, not automated semantic or provider verification. Exact video bytes must match the provider download; a compressed derivative is not interchangeable with the original under this version. A derivative provenance route and authenticated owner approval UI remain outstanding.

This is an offline execution/accounting contract, not a live Flow executor. The current Feral Detroit-style sample remains an experimental benchmark and must not be used as actual Feral product imagery. Existing private preview, site publication and unresolved earlier Flow charge are unchanged.


### Verified web derivative route (V7)

V7 may retain the original Flow download as the ledger artifact while serving an exact reproducible derivative. Use hero_video_derivative.create_web_derivative with a new MP4 destination. The only supported recipe is h264-web-crf25-v1: one video stream, H.264 CRF 25, yuv420p, no audio/subtitle/data streams, fast-start MP4, fixed single-thread encoding, no cropping, retiming, filters, or editorial changes. It records the original and final SHA-256 and FFmpeg binary fingerprint. Derivation verification checks both file hashes, geometry, decoded frame count, rate, duration and stream contract, then repeats the fixed encode and compares the exact output bytes. Different FFmpeg builds or non-reproducible results fail closed. Keep the original build available; this is a same-build reproducibility contract, not a portable claim that any encoder yields identical bytes. Use the original video if the derivative offers no useful improvement.

Delivery.videos remains the actual final reviewed media. Optional delivery.videoDerivations maps a viewport to its exact derivation record. The original download remains immutable in the Flow ledger. Replay checks the source storyboard and video artifacts against the ledger, then proves the derivative from that original. Extract standalone posters again from the final delivered bytes. Require independent optimizedPlaybackVerified for each optimized variant. Existing website hash gate automatically binds the served video and poster to the approved delivery. Legacy routes do not accept this optional derivative field. No generation, account changes, or publication authorized.

### Owner-approval deployment boundary

Inspection of the Next dashboard shows a server-side Supabase operator session (getOperatorSession), an allow-listed operator email, and a same-origin request validator. The local worker's review files are not yet exposed through a trusted authenticated artifact handoff. Do not accept arbitrary filesystem paths or user-supplied approval hashes as substitutes for reviewed media. The existing legacy receipt uses HMAC, so a verifier with the shared key can also sign; that is insufficient for a separated owner-only production signer. Before wiring a live approval UI, implement a trusted immutable review bundle, server-side independent QA validation, an authenticated owner-only signer with a separate private key (public-key verification in the worker), a receipt bound to plan, final delivery AND QA hashes, explicit confirmation of the exact candidate, stale/replay checks, and authenticated access to the media for review. Do not store the signing secret in the worker or create production approval receipts during development. Existing legacy test receipts are not production authorization. The interface is not deployed or enabled by this change.


### Owner review V2: separately signed exact candidate

Storyboard V7 requires Ed25519 owner receipts (schemaVersion 2). Legacy HMAC receipts remain compatible only with legacy plans. The worker verifies the owner public key and configured owner identity, not a signing secret. The signature binds lead, exact plan, final delivery, QA and immutable source-manifest hashes, the owner-reviewed bundle hash, explicit decision and issuance time. Only approved receipts within seven days can advance; reusing a valid receipt for the exact same candidate is idempotent, not authorization of a new candidate. Expired reviews require renewed owner review. The stage controller rechecks approval evidence and the approved delivery hashes before site implementation. Approval never authorizes publication.

Trusted administrator handoff: on a machine with access to the exact reviewed files and FFmpeg build, run hero_owner_review.py --plan PLAN --delivery DELIVERY --qa QA --source SOURCE --review-root PRIVATE_ROOT. This independently reruns the delivery/QA/provenance gates and stages exact video, storyboard, poster, QA screenshot and original source reference bytes in a new lead directory. The directory must not be worker-writable; transfer the finished bundle only through an authorized private channel to the dashboard's owner-controlled review root. No arbitrary filesystem path or upload endpoint is exposed. Review material remains private. An existing active review cannot be overwritten; archive it explicitly before preparing another candidate.

Dashboard: the lead page renders the HeroOwnerReview section only when ENGINE_C_HERO_REVIEW_ENABLED=true, ENGINE_C_HERO_REVIEW_ROOT, ENGINE_C_HERO_OWNER_ID (the authorized Supabase user ID) and ENGINE_C_HERO_OWNER_PRIVATE_KEY_FILE are configured. Only the server-side authenticated owner session may retrieve hash-checked review media (including byte ranges for video) or submit an explicit same-origin JSON decision. Decision is recorded once, atomically, in decision.json; stale bundle hashes, unauthorized users, tampered media and competing decisions are rejected. Keep the Ed25519 private key exclusively in the owner dashboard runtime with strict filesystem permissions. Configure the worker with ENGINE_C_HERO_OWNER_PUBLIC_KEY_FILE and ENGINE_C_HERO_OWNER_ID, plus cryptography. Transfer the signed receipt back through the private handoff as the existing heroHumanApprovalFile. Do not share the private key with the worker, create real decisions during development, expose the review folder through static hosting, or bypass source/QA gates.

Deployment preconditions: separate service identities and access controls, an administrator-controlled bundle transfer, owner-only signing-key provisioning, actual authenticated browser review (including proxy/origin and range playback), and a genuine source-grounded desktop/mobile V7 candidate. Development tests use ephemeral keys and synthetic evidence; they do not establish live authentication, actual QA or a production approval. The feature is disabled by default. No credentials, environment changes, actual review bundles, real decisions or deployment are authorized by the implementation alone.


### Pilot refinement: horizontal action strip and responsive playback (2026-11-30)

Prefer the V7 horizontal_action_strip_v1 storyboardProfile for new desktop and mobile directions. Use four chronologically ordered panels in one horizontal row, left to right. The strip provides action guidance, not the rendered composition; instruct Flow to reconstruct one native full-screen scene from frame one, with no inset, split screen, grid or duplicated subject. The image itself may have portrait panels even for a widescreen video. Preserve the distinct final viewport compositions and check actual output aspect ratio, text-safe regions and subject geometry. The optional versioned profile adds these explicit instructions to the compiled prompt while retaining the existing 180-word limit and legacy prompt hashes. Existing V7 plans without the profile remain valid. Do not infer from this small pilot that horizontal layout guarantees success or that sharing one storyboard is approved. Keep two independently planned storyboard requests and two video requests under the existing V7 ledger.

Feral pilot observations: two 2x2 desktop storyboard attempts leaked inset imagery into the text area. One subsequent horizontal-strip desktop attempt had no visible leakage in 24 sampled frames; the retained mobile candidate had no visible leakage in 16 sampled frames. These are sampled-frame results, not continuous proof of absence. The final round pies are closer to the official reference but still have a puffier rim; product accuracy and usage rights remain unresolved. The selected experimental downloads have suffixes 33e94726 (desktop) and f8d95c55 (mobile). Verified fixed-recipe compression reduced 4,705,383 to 1,533,447 bytes and 5,071,095 to 1,772,600 bytes respectively. Neither sample is an approved V7 delivery. No retrospective ledger entries, approval receipts or credits are inferred.

Responsive implementation guidance: choose native desktop/mobile assets by viewport, load only the active media, mute and play inline, freeze on the last frame for nonlooping clips, and keep the final static poster when playback fails or prefers-reduced-motion is set. Use a stable directional gradient between video and real HTML copy, not baked-in typography. Tune the gradient and composition against actual footage, particularly the brightest transition, rather than assuming dark reference panels guarantee contrast. Preserve a readable two-line mobile headline and accessible CTA, and preserve all existing menu content. The experimental single-video responsive loader is not yet the approved-site gate markup (which currently expects two explicit video elements); do not label it approved or bypass that gate. A reusable production loader/gate migration requires separate tests.

Browser QA guidance: capture actual playing frames at opening, assembly, brightest transition and final reveal; record actual playback timestamp and distinct decoded-frame hashes to avoid repeated stale captures. Check both desktop and small mobile sizes, responsive selection, no horizontal overflow, end state and reduced motion. Feral private preview tested 1440x900, 390x844 and 360x740 with autoplay and ended state; 4 distinct samples each for desktop/mobile, one for small mobile. Refined mobile headline tested at 390,360,320 pixels wide during the flame effect. All 14 menu entries remained present. Sampled screenshots show readable headline/CTA; no numerical contrast audit, continuous human playback signoff, or live authenticated review has been completed. This remains an isolated private preview, not authorization for public deployment. All provider submissions remain manual visible Flow with actual charge reconciliation and permissions.


### Menu and product photography: provisional stock fallback (2026-11-30)

For visual merchandising of products, services and menus, prioritize first_party_exact (verified item identity), then first_party_close (visual match, exact item unconfirmed). first_party_generic is authentic business photography but must not be attributed to a named product without evidence. When those options are insufficient, use stock_provisional with confidence=illustrative and previewOnly=true. Choose a visually relevant, lawfully reusable photo; inspect the actual image and preserve original source page, creator, license and license URL, original and delivered SHA-256, transformations and assigned item ID in the asset manifest. Respect provider limits; do not bypass blocks. If no suitable licensed photo is available, keep a clean text card instead of inventing a match.

Render an always-visible PROVISIONAL IMAGE badge on the image and adjacent explicit disclosure that it is illustrative, not the business's actual product. Keep source/author/license links and required attribution/modification notices accessible. Use OFFICIAL PHOTO / ITEM UNCONFIRMED for first_party_close. Never mix stock into a gallery described as real business photography or use it as verified brand reference for video generation. Do not remove the label at mobile widths or rely on hover. The private preview may use provisional stock while retaining the complete source-reviewed menu; public release requires separate rights and authenticity review and replacement or explicit approved disclosure. Preserve genuine product photos wherever available. This is a documented authoring rule, not a new automatic validation gate.

Feral private pilot: two official close matches and six illustrative stock references (two Wikimedia Commons, four Pexels), each visually inspected. The tomato image is cropped from a two-pizza stock photo to isolate the marinara example. The stock references are approximate, not evidence of the menu ingredients or actual appearance. Record the actual local provenance separately; do not commit third-party media to the shared code repo without rights clearance. The official gallery remains unchanged. No publication or provider generation authorized.


### Component Research First (canonical, 2026-11-30)

Before implementing or materially redesigning ANY major section in any niche or engine, research BOTH 21st.dev and React Bits. Design direction and evidence safety remain authoritative: libraries supply interaction patterns, not site identity. Custom-first is superseded by research-first; use a custom implementation only after documenting why shortlisted patterns are unsuitable. Use public catalog research when MCP is unavailable; record actual attempts, query, source URL, results or observed unavailability, and a hash-bound evidence file. No paid retrieval without authorization. A provider outage is not a silent waiver; independently review the documented fallback. Do not copy code without confirmed commercial-use rights and attribution where required.

For every section category (hero, navigation, products_menu, gallery, services, testimonials, section_transitions, cta, other), record both provider searches, candidate names/URLs and assessments, adapt/custom decision and rationale; nonapplicable optional sections require a reason. Core hero, navigation, transitions and CTA cannot be skipped. The Engine C v4 review run requires a componentResearch path/SHA-256 reference to the v1 report at INDEPENDENT_DESIGN_DIRECTION, bound to the immutable source manifest, before implementation. Legacy v3 runs are not upgraded retroactively; start a new v4 run for material redesign. For new site review manifests set componentResearchPolicyVersion=1 and componentResearch={path,sha256} relative to review folder; active regeneration requires this evidence. Use the same research rules in all engines. Research evidence is structural, not proof of genuine browsing; independent review checks truthfulness, applicability, licenses, accessibility, mobile behavior, performance and reduced motion. Native code adaptation remains preferred over runtime dependency bloat. Existing previews are not retrospectively marked compliant.


### Decorative hero video controls (owner rule)

Never add a visible Play film, Pause film, Resume film or Replay film button, native video control bar, or similar media-player chrome to a decorative website hero. Keep the hero focused on business content and primary CTA. Use muted inline playback, appropriate responsive assets, offscreen pause, static failure/reduced-motion fallback and a deliberate ending. Do not add an endless autoplay loop merely to compensate for removing the button. This rule does not apply to intentionally user-controlled content videos or accessibility controls outside the decorative hero. Before public release, independently check applicable accessibility requirements for automatically moving content (including WCAG 2.2.2); if necessary use an accessible site-level motion preference or a shorter/static treatment rather than restoring hero film chrome. Do not claim reduced-motion support alone establishes WCAG compliance.


### Design agnosticism and CRM-wide visual history (canonical)

Standardize capabilities and safety, never aesthetics. Generate three genuinely divergent, business-specific visual concepts from business evidence and functional requirements, not past lead HTML/CSS, templates, fixed style categories or inherited design tokens. No default editorial, cinematic-dark, serif-luxury, bento, industrial-condensed, or any other aesthetic. Required full-viewport hero motion and responsive functionality are capabilities, not stylistic prescriptions. Do not treat the examples in older skills as preferred aesthetics. Preserve approved functional logic, evidence, rights controls and media assets without inheriting their surrounding layout.

Use the active CRM as source of truth: inventory all leads with generated candidate_url, live_url or urlNova, regardless of status (including unpublished proposals, lost and contacted leads). Reconcile distinct URLs, include desktop/mobile screenshots of actual website (not a proposal wrapper or missing media), and observed interaction evidence. Existing local checkouts are preliminary until linked to the exact CRM version; no generic registry or last-five-only sampling. Previous sites are negative references for the independent judge, never input templates for the visual generator. Compare each of three concepts against every recorded CRM website, and each candidate pair against each other, across hero composition, typography, palette, layout geometry, section sequence, navigation and motion language. Require substantive structural differences and concrete observations; recoloring, font swaps, or more animations do not count as new direction. If an actual reference cannot be accessed or observed, record the blocker and do not invent a PASS. Do not bypass preview access restrictions.

New Engine C review runs use schema v5. INDEPENDENT_DESIGN_DIRECTION requires a crmDesignHistory path/SHA-256 reference with a complete fresh active-CRM inventory (all lead rows, totalLeads, observedAt, complete=true, source=active_crm_read_only), hash-bound actual desktop/mobile PNGs plus interaction witness per distinct prior site URL, all A/B/C desktop mocks bound to prior candidate stage, mobile visuals, seven-dimension per-site and pairwise comparisons, independent reviewer ID, and explicit no-prior-baseline mode. The structural validator is not a visual judge and cannot prove truthfulness or inventory completeness independently; the reviewer must inspect actual CRM provenance, screenshots and motion evidence. Legacy runs remain readable but material redesigns start v5. Other engines follow the same authoring rule; their older deterministic gates are not automatically equivalent to v5. After the independent direction is selected, research both component catalogs and adapt only suitable patterns. Recheck implemented desktop/mobile visuals against the selected concept and CRM history before release. No publication implied.


### Image-first candidate gate (mandatory)

Engine C must generate three original full-page visual concepts directly with an image-generation model in independent contexts, before any website implementation code is authored. No code-rendered screenshots, prior HTML/CSS or prior lead aesthetic reference may serve as candidates. The V5 ENGINE_C_CANDIDATES stage requires generationMethod=image-model, baselineMode=business_sources_only_no_prior_layout_or_css, distinct hash-bound generationContext files, original desktop PNG and original mobileMock path/SHA-256 for each candidate. Six image hashes and three context hashes must be distinct. The independent CRM comparison binds the original desktop and mobile bytes; select before component discovery and implementation. The gate verifies evidence structure, not the authenticity of image generation or temporal sequence; a real independent reviewer must validate these. Historical HTML studies cannot be relabeled. Selected image is the visual parity reference, not DoubleX, On The Spot or any past lead. Historical experiment configs are not valid new lead generation briefs.


### GPT-Taste creative direction for image-first Engine C (mandatory)
Read the real installed gpt-taste skill and the project-specific `prospector-de-sites/skills/engine-c-taste-adapter/SKILL.md` before image generation, at independent design selection and at post-browser visual parity review. The adapter explicitly overrides aesthetic prescriptions, not craft standards. No fixed typography, bento, AIDA, random style selection, mandatory GSAP, stock placeholders or prior-lead baseline. New v5 stages fail closed without actual skill path/hash and adapter evidence, independent reviewer decisions and concrete witnesses. This takes precedence over the legacy portable-critic substitution for Engine C v5 only. No implementation before a real selected image and independent taste judgment. No claim of automatic visual judgment by the structural gate.
