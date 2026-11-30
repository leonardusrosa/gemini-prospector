---
name: redesign-premium
description: Use esta skill ao criar um conceito de site novo para um prospecto sem site OU redesenhar o site existente de um cliente prospectado. Gera HTML/CSS/JS estático, factual, responsivo, contextualmente orientado, cinematográfico e de alta conversão. Usa gpt-taste como CREATIVE DIRECTOR / FRONTEND DESIGN OWNER (3 conceitos estruturais divergentes antes do código), módulo de assinatura obrigatório, /impeccable como bounded execution QA e /copywriting-marketing para mensagem e conversão sob proposições suportadas. Acione quando o usuário pedir "redesenhar site", "criar site do cliente", "conceito de site", "melhorar página", "refazer o site" ou equivalente.
---

# Redesign & Novo Conceito de Site

Crie uma presença digital específica para o negócio, nunca um template genérico com logo/cores trocados. Suporta:

- `siteMode = redesign` para site oficial existente e fraco.
- `siteMode = new_site_concept` para negócio forte sem site oficial confirmado.

A arquitetura de saída continua estática: `sites/[slug]/[slug].html`, CSS inline, vanilla JS, sem React/Next/Tailwind/npm/build.

---

## Regra Fundamental: Website Core Rules & gpt-taste Obrigatórias

Antes de qualquer design, construção, revisão ou QA de site, leia e obedeça `../website-core-rules/SKILL.md`, `../hero-copy-density/SKILL.md` e `~/.gemini/config/skills/gpt-taste/SKILL.md`.
Elas têm precedência absoluta sobre hábitos de LLM e templates pré-concebidos:

- **HARD GATE hero-copy-density (Hero Fact Layers & De-Duplication):** Leia `../hero-copy-density/SKILL.md`. O hero deve conter no máximo 5 camadas fáticas limpas (Eyebrow, Headline, Supporting Copy, CTA, Trust Metadata). Proibido duplicar localização, rating, review count ou telefone entre as camadas do hero. Repetição material resulta em `FAIL`.
- **HARD GATE gpt-taste (Creative Director / Frontend Design Owner):** Leia o arquivo atual de `gpt-taste/SKILL.md`. Não confie em memória. O QA final FALHA se `GPT_TASTE_READ != PASS` ou se `GPT_TASTE_DESIGN_DECISION` estiver ausente/bloqueado.
- **Design Read Obrigatório:** Crie/atualize `sites/[slug]/design-read.md` registrando a leitura de `gpt-taste`, 3 conceitos estruturais, conceito escolhido, `GPT_TASTE_DESIGN_DECISION`, Design DNA (7 campos), checagem de diversidade e módulo de assinatura antes de escrever código.
- **SEM tags, pills, chips ou badges decorativos** (proibido metadata-first capsule UI em hero, cards ou qualquer seção).
- **SEM emoji na UI pública** (use ícones reais em SVG/vetor).
- **SEM travessões em copy pública (`—` ou `–`)** (reescreva a pontuação de forma natural com vírgulas, pontos ou quebras).
- **MAPA EMBED OBRIGATÓRIO:** Se o negócio possui endereço físico verificado para atendimento, a seção de localização DEVE conter iframe do Google Maps responsivo (sem API key). `VERIFIED ADDRESS + NO EMBED => FAIL`.
- **WHATSAPP & SOCIALS:** WhatsApp sempre presente quando verificado (CTA hero, CTA contato, floating CTA sincronizado). Instagram deve ser representado no mockup: se verificado -> link ativo; se não verificado -> disabled/mockup (`aria-disabled="true"`, `tabindex="-1"`, sem inventar link/usuário).
- **MOTION & BEHAVIOR:** Conceitos premium não podem ser estáticos (default `Motion > 0`). Exige transição de header no scroll, reveals de seção em pelo menos 2 grupos, suporte a `prefers-reduced-motion` e fallback no-JS.
- O QA final de qualquer site deve obrigatoriamente executar o **Site Core Rule QA**.

---

## 1. Ordem Absoluta de Prioridades

1. **Integridade factual** — zero invenções. A evidência permanece soberana.
2. **Identidade e ativos reais** — logo, fotos, profissional, local, produto, cores e conteúdo reais.
3. **Referências/requisitos do usuário** — extrair princípios, não clonar skins.
4. **`gpt-taste` = CREATIVE DIRECTOR / FRONTEND DESIGN OWNER** — gera 3 conceitos estruturais divergentes antes do código, escolhe 1, define arquitetura visual, tipografia, hero, ritmo de seções, densidade, apresentação de reviews, módulo de assinatura e julgamento anti-template.
5. **Módulo de Assinatura Obrigatório (`data-role="signature-section"`)** — elemento de destaque interativo ou de alto impacto visual e utilidade real.
6. **Design DNA & Diversidade** — 7 dimensões comparadas aos últimos 3-5 sites publicados. Evitar repetição da mesma gramática visual.
7. **Registro de Recursos de Design (Aura / 21st / Preline)** — materiais brutos auxiliares, nunca donos do design. Proveniência com uso comercial confirmado obrigatória.
8. **OpenDesign = LEGACY ONLY (apenas schema v2)** — não faz parte do fluxo para schema v3+.
9. **Arquitetura estática do Prospector** — HTML/CSS/JS puro sem build toolchain.
10. **`/impeccable` = QA bounded de execução** — craft pixel/espaçamento/responsivo/overflow/tap targets. NÃO é art director.
11. **`/copywriting-marketing` = revisão de mensagem e conversão** — MELHORAR APENAS A EXPRESSÃO DE PROPOSIÇÕES SUPORTADAS. OBRIGATÓRIO ler e aplicar `../hero-copy-density/SKILL.md` garantindo zero repetição de fatos materiais (localização, nota, reviews, telefone) entre as 5 camadas do hero.
12. **Factual Re-check & Auditoria Semântica** — 0 alegações não suportadas após edições de copy.

Quando as skills estiverem instaladas, leia seus `SKILL.md` atuais. Não presuma regras antigas de memória.

**Regra estrutural:** preserve o que já funciona. Use criatividade onde ela tem maior alavanca. Não force novidade site-wide nem permita que um passe posterior reinterprete uma seção já aprovada.

---

## 2. Design Read Obrigatório Antes de Codificar

Crie/salve `sites/[slug]/design-read.md` quando possível. Deve conter:

```text
Business Context
Factual Constraints
Available Real Assets

Hero Mode
Hero Composition
HERO_VISUAL_SOURCE: real-expert | canonical-template | contextual-illustrative
HERO_TEMPLATE_ID: [e.g. dentistry-female or null]
HERO_TEMPLATE_DESKTOP: [e.g. templates/hero-expert/dentistry/female/desktop-ultrawide.webp]
HERO_TEMPLATE_MOBILE: [e.g. templates/hero-expert/dentistry/female/mobile.webp]
HERO_REPRESENTS_ACTUAL_EXPERT: false
HERO_REPRESENTS_ACTUAL_BUSINESS: false
Creative Intervention Scope

GOOGLE_REVIEWS_CHECK: PASS
GOOGLE_REVIEWS_STATE: VERIFIED_STRONG | VERIFIED_AGGREGATE_ONLY | NO_USABLE_REVIEWS | PROFILE_CONFLICT
REVIEW_SECTION_REQUIRED: YES | NO

Creative Direction
Layout Variance
Section Rhythm
Typography Strategy
Color Strategy
Image Strategy

Mobile Art Direction

Motion Intensity
Hero Reveal
Section Reveal Grammar
Image Behavior
Microinteractions
Navbar Behavior
Floating CTA Behavior
Reduced Motion

Density
Anti-Slop Risks
Business-Specific Decisions
```

### Dials

Use 0–10 conscientemente:

- **Design Variance**
- **Motion**
- **Density**

Referências, não regras fixas:

- médico/odontologia: Variance 4–6, Motion 2–4, Density 3–5
- advocacia: 3–5, 1–3
- restaurante: 5–7, 3–6
- academia: 5–7, 4–7
- estúdio criativo: 7–9, 6–9

Não maximize variance sem motivo.

### Creative Intervention Scope

Classifique cada área como `HIGH`, `MEDIUM`, `LOW` ou `FROZEN`.

Exemplo:

```text
Hero: HIGH
Services: MEDIUM
Gallery: LOW
Bio: FROZEN
Contact: FROZEN
```

Se uma seção já passa factualidade, especificidade, responsividade, conversão e acabamento, congele-a.

---

## 3. Perguntas Obrigatórias de Especificidade

Antes e depois da implementação, responda internamente:

1. **Se eu trocar só logo, nome e cor, esta página poderia pertencer a 50 concorrentes?** Se sim, ainda está genérica.
2. **Quais decisões estruturais existem por causa dos ativos reais DESTE negócio?** Deve haver respostas concretas.
3. **Estou apenas trocando “AI slop” por outra estética universal da moda?** Ex.: beige editorial, luxo serif/gold, dark SaaS, glassmorphism, bento, brutalism, Swiss grid.
4. **A novidade prejudicou navegação/conversão?** Se sim, simplifique.
5. **O hero repete informações que aparecem logo abaixo?** Se sim, corte.
6. **Mobile é apenas desktop empilhado?** Se sim, rearticule.
7. **Cada animação melhora hierarquia/percepção de qualidade?** Se não, remova.

---

## 4. Classificação do Hero & Regra Universal de Plano de Mídia (V3.2)

Sob a política V3.2 (`heroMediaPolicyVersion >= 1`), **o plano de mídia visual do hero deve ser SEMPRE full-width (>= 98% da viewport no desktop e no mobile)**.

A estrutura derivada no DOM deve ser `FULL_BLEED` ou `LAYERED`. A estrutura `SPLIT` (coluna de texto + card de imagem emoldurada) é estritamente proibida para todos os heros.

Modos conceituais compatíveis com full-width:

- `expert_fullscreen`: expert real em composição ultrawide de largura total.
- `video_cinema_fullscreen`: vídeo atmosférico/decorativo full-width com copy sobreposta.
- `venue_fullscreen`: ambiente/instalação real em plano de mídia full-width.
- `product_fullscreen`: produto real em plano de mídia full-width.
- `layered_cinema`: camadas visuais integradas sobre plano de mídia full-width.

### Prioridade de Tipo de Mídia (V3.2):
- **Expert real verificado:** preferir IMAGEM REAL DO EXPERT (composição ultrawide).
- **Sem expert verificado:** preferir VÍDEO.
- Hierarquia de fontes: 1. vídeo first-party -> 2. vídeo empacotado em template Aura -> 3. Aura Assets vídeo -> 4. outro vídeo licenciado -> 5. foto first-party -> 6. imagem de template Aura -> 7. Aura Assets imagem -> 8. outra imagem licenciada -> 9. gerada/contextual (último recurso).
- Se template Aura for selecionado pelo GPT-Taste por seu vídeo integrado, mantenha hero + mídia como uma unidade coesa.
- Invariantes de vídeo: `autoplay`, `muted`, `playsinline`, `loop`, `poster` obrigatório. Sem `controls`, sem áudio. Em `prefers-reduced-motion: reduce`: vídeo oculto, poster em exibição.
- Local vendoring: zero CDN Aura em produção; assets na pasta `assets/`.
- Navbar: estritamente neutro de fornecedor ("Reviews", "Testimonials", "What People Say"). Nunca "Google Reviews".

---

## 5. HARD RULE — Expert Fullscreen Hero

Quando o negócio é claramente expert-led e existe foto real verificada do profissional, `expert_fullscreen` é a opção preferencial.

### Desktop

Objetivo padrão:

- hero ~90–100vh quando adequado
- **45–55% do território visual pertence ao expert**
- expert domina a direita/área visual escolhida e chega visualmente à borda
- expert fica **100% opaco, nítido e reconhecível**
- copy ocupa negative space intencional
- 1 CTA primário
- copy density baixa

**A direita pertence ao expert.** Não cubra rosto, torso, roupa/uniforme ou mãos com overlay branco amplo.

Se houver blend/fade, ele pode atuar **somente na fronteira do lado da copy / ambiente**, nunca “lavando” o profissional. O ambiente pode desaparecer; a pessoa não.

Rejeite:

- expert em rounded card/tile
- portrait com moldura/shadow de componente
- expert <30% do hero sem justificativa
- expert ghosted/transparente
- gradient atravessando rosto/corpo
- texto sobre o rosto
- badge colado no retrato
- pessoa visualmente subordinada ao bloco de copy

### Mobile

Mobile NÃO é desktop empilhado.

Composição padrão para `expert_fullscreen`:

```text
TOP ~50–55%     → expert image
BOTTOM ~45–50%  → headline + frase curta + CTA + 1–2 trust facts
```

A primeira dobra (~390×844) deve comunicar:

- quem
- o que faz
- ação principal

**Prioridade:** preserve a presença do expert; se não couber, REMOVA copy secundária antes de reduzir o expert.

Mobile normalmente tem MENOS texto que desktop.

### Assets separados

Quando o posicionamento do sujeito exigir, gere duas composições próprias:

```text
assets/hero-desktop.webp
assets/hero-mobile.webp
```

Não dependa de um único `object-fit: cover` se isso destruir a composição.

### Preservação de identidade

Prioridade de fonte:

1. retrato real verificado
2. ambiente real
3. ativos reais de marca

Se houver extensão/outpainting/composição:

- preserve a identidade real
- nunca regenere/substitua o rosto se isso mudar a pessoa
- não invente equipe/pacientes/ambiente/equipamentos
- prefira manter pixels reais do sujeito e estender apenas o ambiente

Se a geração não preservar a identidade, use composição do sujeito original em ambiente estendido.

---

## 6. HARD RULE — Hero Copy Density

Hero não é biografia nem seção “sobre”. Regra padrão para qualquer hero de alta proeminência (`expert_fullscreen`, `venue_fullscreen`, `product_fullscreen`):

- metadata opcional e discreta
- headline
- **1 frase curta de apoio**
- **1 CTA primário**
- no máximo 2–3 trust facts no desktop
- no máximo 1–2 trust facts no mobile

Referência de comprimento:

- desktop supporting copy: ~20–35 palavras
- mobile supporting copy: ~10–20 palavras

Não repita credenciais/serviços em parágrafo + bullets + badges.

Detalhes vão abaixo da dobra.

### HARD RULE — Proibido metadata pill/bubble no hero

**Nunca use pills, chips, cápsulas ou bubbles para metadata de categoria/localização no hero.** Exemplo proibido:

`Ortodontia & Harmonização · Rio Claro`

Não use isso nem como padrão “premium”.

Se metadata for realmente útil, use:

- plain microtext
- linha tipográfica discreta
- texto simples separado por ponto/divisor

Só use bubble/pill no hero se o usuário pedir explicitamente esse estilo.

---

## 7. Social/Contato no Topo

Quando existirem canais oficiais verificados, torne-os acessíveis cedo sem poluir o hero.

Desktop:

- logo
- navegação
- CTA principal
- ícones/ações compactas para canais úteis (Instagram, Facebook, WhatsApp, telefone) quando reais

Mobile:

- preserve CTA primário + menu
- secundários podem ir para drawer/menu

Nunca invente perfis sociais.

---

## 8. Regras Anti-Slop & Estrutura Visual

Evite padrões genéricos automáticos:

- gradiente roxo/azul SaaS sem contexto
- dark mode + glow blob para negócio local tradicional
- card dentro de card
- toda seção dentro do mesmo tipo de caixa
- três seções seguidas de `heading → paragraph → 3 cards`
- serif = premium por reflexo
- verde + dourado = luxo por reflexo
- beige editorial como “cura” para AI slop
- bento/glass/brutalism/Swiss grid usados como estética universal
- giant centered hero sem motivo

Cards são permitidos quando ajudam scanning, comparação ou agrupamento. Não use card só porque existe conteúdo.

### Section rhythm

Varie de forma coerente:

- split
- imagem/texto assimétricos
- full-width photographic moment
- serviço em hierarquia
- índice factual compacto
- gallery/mosaic guiado pelas fotos reais
- bloco funcional de conversão

Não transforme variedade em caos.

### Serviços

Quando houver evidência factual de prioridade, diferencie serviços principais e secundários. Não invente hierarquia comercial se ela não estiver sustentada.

---

## 9. Imagem Real Deve Influenciar a Estrutura

Ativos reais não são decoração de template.

Pergunta obrigatória:

> O layout funcionaria exatamente igual com imagens stock aleatórias?

Se sim, as imagens reais não estão influenciando a composição o suficiente.

Use fotos reais para determinar:

- hero
- crops
- proporções
- mosaicos
- transições de seção
- campos de fundo
- ritmo visual

**Nunca invente** profissional, equipe, pacientes, clínica, pratos, produtos, resultados, equipamentos, awards ou depoimentos.

Se faltarem imagens, responda com tipografia/layout — não com fotografia falsa.

---

## 10. Mobile Art Direction é Obrigatória

Não apenas reduza o desktop.

No Design Read, decida explicitamente:

- asset separado?
- copy reduzida?
- ordem muda?
- CTA secundário desaparece?
- socials migram para menu?
- crop muda?
- motion reduz?

### First-fold rule

Em hero de alta proeminência, a primeira dobra mobile deve mostrar o valor central + ação principal sempre que razoável. Se não couber, remova metadata/copy secundária/trust facts antes de reduzir o visual principal.

---

## 11. Motion & Behavior Pass — Permanente

Todo site deve tomar uma decisão explícita de motion, inclusive `Motion = 0`.

### Motion Read obrigatório

- Motion Intensity 0–10
- Hero Reveal
- Section Reveal Grammar
- Image Behavior
- Hover/Microinteractions
- Navbar Scroll Behavior
- Floating CTA Behavior
- Reduced Motion

### Vocabulário recomendado

Não use o mesmo fade-up em tudo.

- texto: opacity + translate discreto
- hero/expert/imagem: mask/clip/reveal ou scale muito pequeno
- cards: stagger curto
- gallery/mosaic: reveal seguindo a hierarquia visual
- bio: image/text paired reveal
- contato: reveal mínimo

Normalmente execute reveal **uma vez**.

### GSAP

Pode usar GSAP/ScrollTrigger em HTML estático quando melhorar a experiência.

Permitido:

- CDN estável/pinado ou asset local
- transform/opacity/clip-path
- hero choreography restrita
- reveal de seções
- microinterações

Proibido:

- scroll-jacking
- parallax gratuito
- partículas
- glow decorativo contínuo
- longas timelines que atrasam conteúdo
- animação word-by-word por padrão
- loops sem função
- tudo começando invisível e dependente de JS

**No-JS fallback:** conteúdo continua visível se a biblioteca falhar.

**Reduced motion:** respeite `prefers-reduced-motion: reduce`; remova atrasos/reveals e deixe conteúdo imediatamente visível.

### Hero reveal

Quando `Motion > 0`, planeje sequência curta, normalmente <1.2s:

1. visual principal resolve
2. headline
3. supporting copy
4. CTA
5. trust facts

Não anime cada palavra.

### Navbar

Quando fizer sentido:

- sticky
- transição sutil de estado após scroll
- smooth anchor navigation
- offset correto para header fixo

### Floating CTA

Evite CTA duplicado simultâneo. Se o hero já tem WhatsApp:

- floating CTA pode ficar oculto/minimizado enquanto o CTA do hero está visível
- aparece depois que o hero sai da viewport, preferencialmente via `IntersectionObserver`

### Microinteractions

Use feedback contido:

- underline
- color/border shift
- arrow 2–4px
- leve elevação

Sem bounce/neon/scale exagerado.

---

## 12. Factualidade para `new_site_concept`

Para negócio sem site:

- use Google Business Profile/Maps, redes oficiais e fontes públicas verificáveis
- não crie marca/persona/conteúdo fictício
- não invente serviços, preços, anos, credenciais, equipamentos, equipe, garantias
- não crie “site anterior” falso
- comparator/proposta devem dizer presença atual vs conceito de site
- outreach nunca deve dizer “redesenhei seu site”

Se o conteúdo for limitado, faça um site mais simples. Não compense lacunas com hallucination.

---

## 13. Localização de Mercado

Use `country`, `locale`, `language` e `phoneCountryCode` do lead.

- `pt-BR`: português brasileiro natural
- `pt-PT`: português europeu natural

Não traduza nomes próprios, marcas ou credenciais factuais sem motivo.

Telefone/WhatsApp deve usar número internacional normalizado pelo market service; não assuma `+55` globalmente.

---

## 14. Implementação Estática

Gere `sites/[slug]/[slug].html` com:

1. HTML5 semântico (`header`, `main`, `section`, `footer`).
2. CSS inline organizado via `:root`.
3. Vanilla JS.
4. CTA real (WhatsApp/telefone/booking) conforme o negócio.
5. endereço/horário/mapa factuais.
6. editor `sites/[slug]/[slug]-editor.html` via `references/editor-visual.md`.
7. sem React/Next/Tailwind/npm/build.

Dependências JS externas só quando justificadas e com fallback.

---

## 15. QA Final — /impeccable + /copywriting-marketing Bounded

Após implementação e renderização no navegador, e antes do review determinístico final e deploy, execute as duas revisões obrigatórias via slash commands:

### A. `/impeccable` (Bounded Execution QA)
Verifica qualidade de execução sobre o resultado renderizado (desktop, mobile e proposta); **NÃO é art director e não inicia outro redesign**.
- Owns: pixel/craft quality, espaçamento/ritmo, comportamento responsivo, ausência de overflow horizontal, crop e contraste WCAG AA, focus/hover states, tap targets, alinhamento, defeitos de ritmo visual, estados incompletos de UI e polimento moderado.
- Classifique findings em `CRITICAL`, `REAL IMPROVEMENT` e `OPTIONAL/TASTE`.
- Aplique obrigatoriamente `CRITICAL` e `REAL IMPROVEMENT`. Não redesenhe infinitamente por gosto opcional.
- **NÃO DEVE:** substituir a direção visual escolhida por gosto pessoal, redesenhar o site inteiro ou sobrepor a direção de arte aprovada pelo GPT-Taste sem um defeito concreto de usabilidade ou qualidade.
- Se acreditar que a direção de design em si é fundamentalmente defeituosa, deve retornar:
  ```text
  ESCALATE_TO_GPT_TASTE
  ```
  em vez de tentar redesenhá-la silenciosamente.
- Teste pelo menos: 360, 390/393, 768, 1024, 1440.

### B. `/copywriting-marketing` (Bounded Mensagem & Conversão)
Revisa todo o texto voltado ao usuário no site, proposta, botões de CTA, navegação, cabeçalhos de avaliações, notas e assistente.
- Owns: linguagem voltada ao cliente, headings, redação de CTAs, hierarquia de mensagens, clareza, persuasão, comunicação da proposta e remoção de jargão de auditoria.
- **NÃO possui** o design visual. Pode recomendar mudanças de layout APENAS quando diretamente necessárias para a hierarquia da mensagem (ex.: CTA soterrado, hierarquia de títulos conflita com mensagem, proposta de valor essencial aparece tarde demais). Tais recomendações voltam ao GPT-Taste se alterarem a estrutura visual do frontend.
- **Restrição estrita:** MELHORAR APENAS A EXPRESSÃO DE PROPOSIÇÕES SUPORTADAS. Nunca criar nova proposição de negócio, médica, operacional ou de relacionamento apenas porque soa melhor.
- Detecte e elimine vazamento de linguagem interna de auditoria (ex.: *"Área de atuação informada nos registros públicos consultados"*, *"O que aparece no perfil público"*, *"Conteúdo limitado ao que foi verificado para esta primeira versão"*).
- Substitua cabeçalhos robóticos por redação natural e convidativa (direção recomendada: *"O que dizem sobre a [Clínica]"*, *"Algumas avaliações públicas disponíveis no perfil da clínica"*).
- Elimine ressalvas defensivas que assustam o visitante.
- **Proibições sem evidência explícita:**
  - Adjetivos de qualidade: *acolhedor*, *personalizado*, *especializado*, *premium*, *cuidadoso*.
  - Alegações operacionais: *agendamento*, *horários reservados*, *atendimento individualizado*.
  - Alegações médicas/processuais: *diagnóstico individualizado*, *prevenção e cuidados clínicos gerais*, *tratamentos personalizados*.
  - Alegações de estrutura: *ambiente planejado para o seu conforto*, *espaço moderno e equipado*.
  - Alegações relacionais: *pacientes*, *clientes da clínica*, *nossa equipe*.
  - Inferência geográfica: endereço em bairro específico não autoriza *"centro de [cidade]"*.
  - Autores de review público não são automaticamente pacientes/clientes verificados.
- **Invariante factual:** a melhoria de persuasão NUNCA pode inventar serviços, credenciais, preços, horários, garantias ou alterar depoimentos reais. A evidência continua soberana.

### C. Hierarquia de Resolução de Conflitos de Autoridade

Em caso de divergência, a autoridade resolve estritamente nesta ordem:

```text
FACTUAL/EVIDENCE SAFETY
>
GPT-TASTE DESIGN DIRECTION
>
/COPYWRITING-MARKETING FOR MESSAGE/COPY
>
/IMPECCABLE FOR EXECUTION CRAFT
```

Exemplos:
- **Impeccable não gosta do layout editorial mas não aponta defeito técnico:** a decisão do GPT-Taste prevalece.
- **Copywriting diz que a hierarquia do headline enfraquece a conversão:** GPT-Taste avalia a alteração estrutural no visual.
- **GPT-Taste quer uma alegação de serviço sem respaldo probatório:** a evidência vence; o design se adapta.
- **Impeccable encontra overflow no mobile:** a correção técnica é obrigatória, independente de preferência estética.
- **Soberania factual:** nenhuma skill (GPT-Taste, Impeccable, OpenDesign, Copywriting) pode ignorar a evidência factual.

### D. Factual Re-check + Auditoria Semântica de Claims
Após as alterações visuais e de copy, a checagem de campos protegidos NÃO é suficiente:
1. Calcule o diff de copy voltado ao usuário.
2. Extraia toda asserção adicionada ou fortalecida.
3. Classifique como `SUPPORTED`, `NONFACTUAL_UI_COPY` ou `UNSUPPORTED`.
4. Qualquer alegação `UNSUPPORTED` causa reprovação imediata (`FACTUAL_RECHECK: FAIL` e `SEMANTIC_CLAIM_AUDIT: FAIL`).
5. Revalide os campos protegidos (telefone, WhatsApp, endereço, rating, contagem de reviews, serviços verificados).

### E. Semântica Fail-Closed
Estados permitidos: `PASS` ou `PASS_AFTER_CHANGES` (além de `SEMANTIC_CLAIM_AUDIT: PASS`). Se qualquer skill estiver indisponível (`BLOCKED_SKILL_UNAVAILABLE`), o site NÃO pode ser marcado como publish-ready.

### Site Core Rule QA (Obrigatório)

Execute a checagem explícita de `../website-core-rules/SKILL.md`:

```text
SITE CORE RULE QA

Decorative pills/tags/chips/badges: NONE
Emoji in public UI: NONE
Visible em dash (—): NONE
Visible en dash (–) used as punctuation: NONE
Hero metadata capsule: NONE
CTA buttons/icons remain functional: PASS
```

Faça uma busca textual no HTML final por `—` e `–` e revise qualquer ocorrência visível ao usuário.

Faça **1 passe consolidado de correção** e uma rechecagem.

### QA específico de hero proeminente

Desktop:
- o visual principal possui território próprio?
- está sendo lavado por overlay?
- copy está curta?
- CTA é óbvio?

Mobile:
- visual principal ocupa a primeira metade quando esse é o conceito?
- copy foi realmente reduzida?
- CTA aparece cedo?
- é uma composição própria, não desktop empilhado?

---

## 16. Workflow Permanente (Sequência Canônica de 19 Passos)

```text
1. Coleta e verificação de evidências
2. GPT-Taste: 3 conceitos estruturais divergentes
3. GPT-Taste: seleção da direção de arte
4. Registro de Design DNA + checagem de diversidade
5. Escolha do módulo de assinatura (data-role="signature-section")
6. Consulta ao registro de recursos (se aplicável)
7. Implementação estática HTML/CSS/JS pura
8. Browser QA (desktop 1440x900 e mobile 390x844)
9. Revisão de implementação pelo GPT-Taste (verificar execução)
10. Correções de design (se exigidas)
11. /impeccable: revisão de execução de craft (bounded QA)
12. Correções do Impeccable
13. /copywriting-marketing: revisão de mensagem/conversão
14. Correções de copy
15. Semantic claim audit + Factual re-check (0 alegações não suportadas)
16. Gates determinísticos (site/hero/reviews/conversão) + Proposal QA
17. Vercel build
18. Deploy + Live browser QA
19. Promoção local no CRM para publicado
```

> **Atenção:** O GPT-Taste intervém em dois momentos cruciais:
> - **Antes da implementação:** dono da direção de arte (`GPT_TASTE_DESIGN_DECISION`).
> - **Depois do browser QA:** verificação se a implementação realmente reflete a direção aprovada (`GPT_TASTE_IMPLEMENTATION_REVIEW`).

Durante benchmark/teste, pare para aprovação humana antes de deploy/outreach.
Depois de aprovação, o fluxo normal pode seguir para proposta/deploy conforme as outras skills.

---

## 17. Comparador e CRM

1. `redesign`: comparar site atual vs nova versão.
2. `new_site_concept`: presença atual (Maps/redes) vs conceito.
3. atualizar o mesmo lead no CRM; não duplicar.
4. não registrar outreach durante geração de site.

A mudança de status deve seguir o lifecycle atual do CRM e nunca implicar contato/envio sem autorização específica.

---

## 18. HARD RULE — Companion Research, Hero Engineering & Performance References

Estas referências fazem parte do workflow desta skill; não são documentação opcional:

```text
references/first-party-source-crawl.md
references/design-performance-playbook.md
```

Quando `Hero Mode = expert_fullscreen`, leia também:

```text
references/expert-hero-generation.md
```

### Existing-site research

Para `siteMode = redesign`, **não finalize o Design Read com evidência apenas da homepage** quando houver subpáginas oficiais úteis e descobríveis.

Antes do Design Read final:

```text
official domain
→ homepage
→ targeted same-domain source-tree crawl
→ facts/assets + provenance
→ asset manifest
→ FACTUAL SOURCE SET
→ DESIGN READ
```

Serviços/especialidades, equipe/expert, instalações/gallery e contato/localização são páginas prioritárias. O crawl é dirigido e normalmente depth ~2–3, não spider indiscriminado.

### Subject-safe hero rendering

`cover` nunca é um requisito. Não use `background-size: cover`/`object-fit: cover` se ele cortar ou ampliar destrutivamente o sujeito principal em widescreen.

Quando necessário, use:

- asset dedicado desktop/mobile;
- `<picture>` e posicionamento controlado;
- `contain` + anchoring;
- source-preserving compositing.

Se houver gradient/overlay para legibilidade da copy, restrinja-o ao território da copy/ambiente. **Nunca lave o expert.**

Quando composição/outpainting revelar bordas retangulares, dissolva essas bordas de forma sutil no background. Isso é condicional, não efeito obrigatório.

### Header — default condicional

Prefira header primário limpo em vez de `utility bar + navbar` redundantes. Mantenha utility bar quando ela tiver utilidade comercial real.

Glass/translucency pode ser usada sobre hero imersivo quando melhorar legibilidade e fizer sentido para a identidade. **Glassmorphism não é estética padrão.** Valores CSS exatos do playbook são referência, não tokens universais.

### Mobile immersive flow

Para `expert_fullscreen`/hero imersivo no mobile, evite por padrão o retrato recortado numa caixa superior visualmente desconectada de um card branco inferior. Quando compatível com a direção, use continuidade/fade suave entre visual e copy.

### HARD RULE — image performance

- hero/LCP **não** usa `loading="lazy"`;
- use `fetchpriority="high"` no `<img>` LCP quando adequado;
- preload desktop/mobile hero quando forem recursos críticos conhecidos;
- `<img>` deve ter `width`/`height` intrínsecos quando conhecidos para reduzir CLS;
- imagens abaixo da dobra usam `loading="lazy"` + `decoding="async"` por padrão;
- prefira WebP/AVIF/formatos modernos e compressão perceptual apropriada.

Qualidade WebP, dimensão 2x e budgets de KB são **heurísticas**, não hard limits. Não degrade rosto/ativo real para atingir número arbitrário.

### Location conversion module

Quando localização física for relevante à conversão, prefira módulo compacto com endereço factual + CTA direto de rota. Map iframe é opcional e, se abaixo da dobra, deve ser lazy-loaded.

Não force mapa em todo site.

### Workflow efetivo

Interprete o workflow da seção 16 como:

```text
RESEARCH
→ FIRST-PARTY SOURCE TREE (redesign)
→ FACTUAL SOURCE SET + ASSET MANIFEST
→ DESIGN READ
→ SELECT HERO MODE
→ HERO ASSET/RENDERING STRATEGY
→ DEFINE CREATIVE INTERVENTION SCOPE
→ GPT-TASTE ART DIRECTION
→ STATIC BUILD
→ MOBILE-SPECIFIC PASS
→ IMAGE/PERFORMANCE PASS
→ MOTION & BEHAVIOR PASS
→ IMPECCABLE QA
→ SCREENSHOT REVIEW
→ HUMAN APPROVAL
```

### QA adicional obrigatório

Além da seção 15, confirme:

- subpáginas oficiais relevantes foram consideradas no redesign;
- hero não perde cabeça/torso/sujeito em 1280/1440 e telas mais largas;
- nenhum `cover` destrutivo;
- nenhum gradient cruza/lava o sujeito;
- hero não foi lazy-loaded;
- preload/fetchpriority foram usados apenas quando realmente críticos;
- dimensões intrínsecas evitam CLS evitável;
- imagens abaixo da dobra estão lazy/async salvo exceção justificada;
- glass/map/vignette/fades aparecem somente quando justificados pelo caso.

### Design agn?stico obrigat?rio
Nenhuma est?tica preferencial. Gerar tr?s conceitos independentes a partir das evid?ncias do neg?cio, sem reutilizar HTML/CSS, layout ou tokens est?ticos de outros leads. O hist?rico visual do CRM ativo ? refer?ncia negativa para o avaliador independente, n?o template de gera??o. Seguir o gate v5 e a regra Component Research First ap?s a dire??o visual.
