[English](./layering-recipes.md) · [简体中文](./layering-recipes.zh-CN.md) · [日本語](./layering-recipes.ja.md) · **한국어** · [Português (BR)](./layering-recipes.pt-BR.md) · [Español](./layering-recipes.es.md) · [Français](./layering-recipes.fr.md) · [Deutsch](./layering-recipes.de.md)

# Nano Banana 3 레이어링 프롬프트 레시피

이 4가지 실전 프로덕션 템플릿은 Google 공식 개발자 문서(`gemini-nano-banana-3` Interactions API)와 커뮤니티에서 검증된 워크플로우를 바탕으로 정리했습니다. 바로 복사해서 상황에 맞게 수정해 사용하세요.

---

## 1. 포스터 & 이커머스 4레이어 분해 (Z-Order + 배경 인페인팅)

**활용 사례:** 포스터, 이커머스 히어로 이미지, 프로모션 비주얼을 단 한 번의 패스로 전체 캔버스에 픽셀 정렬된(full-canvas-registered) 4개의 RGBA 레이어로 분리합니다. 웹/디자인 툴에서 배경 교체(Layer 0 Swap)나 2.5D 패럴랙스 합성에 바로 활용할 수 있습니다.

### 주요 API 파라미터
- `generation_config.thinking_level`: `"high"` (다중 레이어 공간 설계에는 높은 추론 깊이가 필요합니다)
- `response_format.background`: 기본값 유지 또는 `"auto"` (다중 레이어 분해 요청 전체에 완전 투명을 강제하지 마세요. 그렇지 않으면 Layer 0 배경이 손실됩니다)
- `response_format.mime_type`: `"image/png"`

### 바로 복사해 쓰는 프롬프트

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### 주의사항 & 베스트 프랙티스
- 반드시 `full-canvas registered`와 `do not re-center, enlarge, or crop any layer`를 포함하세요. 이 제약이 없으면 모델이 분리된 피사체를 자동으로 가운데 정렬하고 확대해 픽셀 정렬 합성이 깨지기 쉽습니다.
- Layer 0에는 `fully inpainted background with all foreground ... removed`를 명시적으로 지정해 가려져 있던 배경 영역이 깔끔하게 복원되도록 하세요.

---

## 2. 애니메이션 & VTuber 캐릭터 RGBA 파츠 분할 (Live2D 대응)

**활용 사례:** 애니메이션 일러스트나 VTuber 캐릭터 포트레이트를 WebGL 또는 Live2D 스켈레탈 리깅에 바로 투입할 수 있는 제자리(in-place) 투명 RGBA 파츠로 분할합니다.

### 주요 API 파라미터
- `response_format.background`: `"transparent"` (단일 파츠 제자리 분할 또는 `previous_interaction_id`를 활용한 멀티턴 추출 시 사용)
- `response_format.image_size`: `"2K"` (잔머리, 속눈썹, 얼굴 디테일을 선명하게 보존합니다)
- `generation_config.thinking_level`: `"high"`

### 바로 복사해 쓰는 프롬프트 (제자리 파츠 추출)

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### 주의사항 & 베스트 프랙티스
- **목 틈새 방지:** 목 상단 경계를 반투명으로 페더링하거나 페이드 처리하지 마세요. 턱선 뒤쪽으로 불투명한 단색 목 기둥을 약 50px 위로 연장해 두면 고개를 돌려도 빈 틈이 드러나지 않습니다.
- **키프레임 감은 눈 레이어:** 동일한 좌표에 독립된 감은 눈 레이어를 생성하고 뜬 눈 레이어와 개폐도 `[0.18, 0.56]` 구간에서 크로스페이드하면 메시 변형(mesh deformation)만 쓰는 것보다 훨씬 깔끔한 결과를 얻을 수 있습니다.
- **경계 디스필(Edge Despill):** 그린 스크린 배경(예: `#00FF00`)에서 추출할 때는 후처리 단계에서 RGB edge-bleed와 green despill을 함께 적용해 어둡거나 초록빛이 도는 테두리 프린지를 제거하세요.

---

## 3. 라이브 텍스트 & HEX 컬러 고정 레이어드 편집 가능 SVG

**활용 사례:** 실제 `<text>` 노드와 정확한 브랜드 컬러를 유지한 편집 가능한 벡터 포스터, SaaS 아키텍처 다이어그램, 브랜드 에셋을 내보냅니다.

### 주요 API 파라미터
- `generation_config.image_config.task`: `"svg_layering"` (참고: `svg_layering`은 **싱글턴(single-turn)** 요청만 지원합니다)
- `generation_config.thinking_level`: `"medium"` 또는 `"high"`
- `response_format.mime_type`: `"image/svg+xml"` 또는 `svg_layering`과 함께 사용하는 표준 이미지 포맷

### 바로 복사해 쓰는 프롬프트

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### 주의사항 & 베스트 프랙티스
- `task: "svg_layering"`을 사용할 때는 `previous_interaction_id`로 멀티턴 호출을 체이닝하지 **마세요**. 컬러를 확정하기 전에 레이아웃을 반복 탐색해야 한다면, 먼저 일반 멀티턴 모드에서 레이아웃 탐색을 마친 뒤 정확한 `#HEX` 값, 따옴표로 묶은 문구, 서체 이름을 싱글턴 요청에 고정해 전달하세요.
- 실사 같은 조명, 필름 그레인, 복잡한 그라데이션 요청은 피하세요. 출력이 임베디드 래스터 이미지나 파편화된 벡터 패스로 열화될 수 있습니다.

---

## 4. 깔끔한 투명 PNG 누끼 & 2D 게임 스프라이트

**활용 사례:** 흰색이나 회색 테두리 프린지 없이 순수한 알파 채널이 필요한 2D 게임 스프라이트 시트, UI 아이콘, 스티커, 슬라이드/웹 콜라주 에셋 제작에 적합합니다.

### 주요 API 파라미터
- `response_format.background`: `"transparent"` (투명도는 API 파라미터로 제어하고, 프롬프트에는 배경을 절대 묘사하지 **마세요**)
- `response_format.mime_type`: `"image/png"`
- `response_format.aspect_ratio`: 필요에 따라 지정(예: `"1:1"` 또는 `"16:9"`). 프롬프트 본문 안에 해상도나 종횡비를 적지 **마세요**

### 바로 복사해 쓰는 프롬프트

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### 주의사항 & 베스트 프랙티스 (충돌 단어 차단 목록)
- **`checkerboard`, `transparent grid`, `chessboard`를 절대 사용하지 마세요:** 모델이 PNG 픽셀 안에 실제로 흑백/회색 격자 무늬를 그려 넣습니다.
- **어떠한 배경 환경이나 단색 배경도 묘사하지 마세요** (예: `on a white background`, `studio backdrop`, `minimalist room`): 배경을 설명하면 피사체 외곽선에 반투명 색상 프린지가 생겨 알파 누끼 품질이 떨어집니다.
- **`task: "upscale"` 요청에는 텍스트 프롬프트를 붙이지 마세요:** 투명 에셋을 4K/8K로 업스케일할 때는 이미지 입력만 전달하고 `aspect_ratio`를 생략해야 합니다. 텍스트를 포함하면 `400` 오류가 발생합니다. 또한 이미지 출력이 잘리는 것을 막기 위해 `max_output_tokens` 설정도 피하세요.
