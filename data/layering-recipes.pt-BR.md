[English](./layering-recipes.md) · [简体中文](./layering-recipes.zh-CN.md) · [日本語](./layering-recipes.ja.md) · [한국어](./layering-recipes.ko.md) · **Português (BR)** · [Español](./layering-recipes.es.md) · [Français](./layering-recipes.fr.md) · [Deutsch](./layering-recipes.de.md)

# Receitas de Prompt do Nano Banana 3 para Separar Imagem em Camadas

Estes 4 modelos prontos para produção foram extraídos da documentação oficial para desenvolvedores do Google (`gemini-nano-banana-3` Interactions API) e de fluxos validados pela comunidade para usar IA para separar imagem em camadas. Copie e adapte diretamente.

---

## 1. Dividir Pôster e E-commerce em 4 Camadas (Ordem Z + Inpainting de Fundo)

**Caso de Uso:** Dividir imagem em camadas (4 camadas RGBA alinhadas em todo o canvas) em uma única passada — ideal para pôsteres, imagens hero de e-commerce ou peças promocionais, pronto para troca de fundo (Layer 0 Swap) ou composição parallax 2.5D em ferramentas de design e web.

### Principais Parâmetros da API
- `generation_config.thinking_level`: `"high"` (o planejamento espacial multicamadas exige alta profundidade de raciocínio)
- `response_format.background`: mantenha o padrão ou `"auto"` (não force transparência total em toda a requisição multicamadas, senão o fundo da Layer 0 será perdido)
- `response_format.mime_type`: `"image/png"`

### Prompt Pronto para Copiar

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### Armadilhas e Boas Práticas
- Inclua sempre `full-canvas registered` e `do not re-center, enlarge, or crop any layer`. Sem essas restrições, o modelo tende a centralizar e ampliar automaticamente os objetos isolados, quebrando o alinhamento por pixel na composição.
- Especifique explicitamente `fully inpainted background with all foreground ... removed` para a Layer 0, garantindo que as áreas ocluídas sejam reconstruídas de forma limpa.

---

## 2. Separar Partes RGBA de Personagem Anime e VTuber (Pronto para Live2D)

**Caso de Uso:** Separar uma ilustração de anime ou retrato de personagem VTuber em partes RGBA transparentes na posição original, prontas para rigging esqueletal em WebGL ou Live2D.

### Principais Parâmetros da API
- `response_format.background`: `"transparent"` (para extração de parte única na posição original ou extração multi-turno via `previous_interaction_id`)
- `response_format.image_size`: `"2K"` (preserva fios finos de cabelo, cílios e detalhes faciais)
- `generation_config.thinking_level`: `"high"`

### Prompt Pronto para Copiar (Extração de Partes na Posição Original)

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### Armadilhas e Boas Práticas
- **Evitando Lacunas no Pescoço:** Nunca suavize (feather) nem faça fade para semitransparente na borda superior do pescoço. Estenda um cilindro sólido e opaco do pescoço ~50px para cima atrás da linha do maxilar, para que a rotação da cabeça nunca exponha um vão.
- **Camada de Olho Fechado com Keyframe:** Gerar uma camada independente de olho fechado exatamente nas mesmas coordenadas e fazer cross-fade com a camada de olho aberto na faixa de abertura `[0.18, 0.56]` entrega resultados muito mais limpos do que apenas deformação de malha.
- **Despill nas Bordas:** Ao extrair a partir de uma base em tela verde (ex.: `#00FF00`), combine o pós-processamento com sangria de borda RGB (edge-bleed) e despill verde para eliminar contornos escuros ou esverdeados.

---

## 3. SVG Editável em Camadas com Texto Vivo e Trava HEX

**Caso de Uso:** Exportar pôsteres vetoriais editáveis, diagramas de arquitetura SaaS ou ativos de marca com nós `<text>` reais e cores exatas da marca.

### Principais Parâmetros da API
- `generation_config.image_config.task`: `"svg_layering"` (nota: `svg_layering` exige uma requisição de **turno único**)
- `generation_config.thinking_level`: `"medium"` ou `"high"`
- `response_format.mime_type`: `"image/svg+xml"` ou formato de imagem padrão combinado com `svg_layering`

### Prompt Pronto para Copiar

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### Armadilhas e Boas Práticas
- **Não** encadeie chamadas multi-turno com `previous_interaction_id` ao usar `task: "svg_layering"`. Se precisar iterar no layout antes de travar as cores, finalize primeiro a exploração de layout no modo multi-turno padrão ou fixe os valores `#HEX` exatos, o texto entre aspas e as fontes nomeadas em um único turno.
- Evite pedir iluminação fotorrealista, granulação de filme ou gradientes complexos, pois isso pode fazer a saída degradar para imagens raster embutidas ou caminhos vetoriais fragmentados.

---

## 4. Recorte Limpo em PNG Transparente e Sprite 2D para Jogos

**Caso de Uso:** Sprite sheets 2D para jogos, ícones de UI, adesivos e ativos de colagem para slides/web que exigem um canal alfa puro em PNG transparente, sem bordas brancas ou acinzentadas.

### Principais Parâmetros da API
- `response_format.background`: `"transparent"` (deixe o parâmetro da API controlar a transparência; **não** descreva nenhum fundo no prompt)
- `response_format.mime_type`: `"image/png"`
- `response_format.aspect_ratio`: especifique conforme necessário (ex.: `"1:1"` ou `"16:9"`); **não** escreva dimensões ou proporções dentro do prompt

### Prompt Pronto para Copiar

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### Armadilhas e Boas Práticas (Lista de Palavras Conflitantes)
- **Nunca use `checkerboard`, `transparent grid` ou `chessboard`:** O modelo vai literalmente pintar quadradinhos pretos/brancos/cinzas nos pixels do PNG.
- **Nunca descreva nenhum ambiente de fundo ou cenário sólido** (como `on a white background`, `studio backdrop` ou `minimalist room`): Descrever um fundo introduz halos semitransparentes ao longo das bordas do objeto, degradando a qualidade do recorte alfa.
- **Não anexe prompt de texto em requisições `task: "upscale"`:** Ao ampliar ativos transparentes para 4K/8K, envie apenas a imagem de entrada e omita `aspect_ratio` — incluir texto dispara um erro `400`. Evite também definir `max_output_tokens`, pois isso pode truncar a saída da imagem.
