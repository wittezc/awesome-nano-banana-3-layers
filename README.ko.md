[English](./README.md) · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · **한국어** · [Português (BR)](./README.pt-BR.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — AI 이미지 레이어 분리 사례

<p align="center">
  <img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="800" />
</p>

Google Nano Banana 3(`gemini-nano-banana-3`)의 AI 이미지 레이어 분리 및 그림 레이어 분리, 픽셀 정렬 투명 PNG(RGBA) 추출, 편집 가능한 SVG 생성 사례를 확인하세요. 커뮤니티에서 검증된 Live2D 파츠 분리 워크플로우와 API 설정을 정리했습니다.

![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**바로가기:** [툴 & 데모](#오픈소스-레이어링-툴--라이브-데모) · [프롬프트 레시피](#복사해서-바로-쓰는-레이어링-프롬프트-레시피) · [캐릭터, Live2D & VTuber 리깅 (12)](#캐릭터-live2d--vtuber-리깅) · [포스터, 이커머스 & 디자인 레이어 (3)](#포스터-이커머스--디자인-레이어) · [2.5D, 3D 씬 & 게임 환경 (5)](#25d-3d-씬--게임-환경) · [레이어링 기법, 데모 & 워크플로우 (18)](#레이어링-기법-데모--워크플로우) · [FAQ](#자주-묻는-질문-faq) · [공식 문서](#google-공식-레퍼런스)

> 레이어링된 애니메이션 아트를 바로 작동하는 VTuber 또는 PNGTuber 아바타로 만들고 싶으신가요? [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) (또는 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers))를 사용해 보세요.

## 오픈소스 레이어링 툴 & 라이브 데모

| 프로젝트 | 카테고리 | Stars | 라이브 데모 | 주요 기능 |
| --- | --- | ---: | --- | --- |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [데모](https://scumble-app.github.io/scumble/) | 모든 편집 결과를 색상 매칭된 레이어로 변환하고 PSD 내보내기를 지원하는 오픈소스 데스크톱 AI 인페인팅 에디터입니다. |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [데모](https://xikhar.github.io/playbanana3/) | Nano Banana 3의 Depth, Normal, Segment, 배경 맵을 활용한 브라우저 기반 3D 씬 재구성 툴입니다. |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [데모](https://vitasid57.github.io/nanobanana3-live2d-playground/) | NB3 RGBA 레이어 기반의 제로 의존성 WebGL Live2D 및 9레이어 3D 크리스탈 해부학 플레이그라운드입니다. |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | 레이어드 AI 과학 도표를 편집 가능한 SVG/PPTX 덱으로 분리하고 resvg 픽셀 차이(pixel-diff) QA를 수행합니다. |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [데모](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | Nano Banana 3로 한 번에 애니메이션 게임 스프라이트 GIF를 생성하는 AI Studio 앱입니다. |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | NB3 RGBA 레이어, SVG, 마스크, 8K를 다루는 실행 가능한 TypeScript, Python, REST 스타터입니다. |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | 25개 파츠 RGBA 캐릭터 추출기 및 제로 의존성 WebGL2 Live2D 변형 메시 리그 뷰어입니다. |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | NB3 맵을 이용해 평면 2D 이미지를 리라이팅 가능한 2.5D 씬으로 변환하는 FastAPI + Three.js 앱입니다. |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | 공간 캔버스, 노드 워크플로우, 레이어 스튜디오, 스프라이트 게임을 갖춘 제로 빌드 로컬 NB3 워크벤치입니다. |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | NB3 투명 일러스트로부터 백엔드 없는 인터랙티브 E-카드를 생성하는 Antigravity 스킬입니다. |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | NB3 투명 PNG 누끼 이미지로 촉각적인 16:9 HTML 기술 발표 슬라이드를 제작하는 에이전트 스킬입니다. |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [데모](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | 단일 2D 콘셉트 아트를 Godot 4 및 WebGL2용 5플레인 HD-2D 씬으로 변환하는 파이프라인입니다. |

## 복사해서 바로 쓰는 레이어링 프롬프트 레시피

아래 템플릿을 펼쳐 바로 사용할 수 있는 프롬프트를 복사하세요:

<details>
<summary><strong>1. 포스터 &amp; 이커머스 4레이어 분해 (Z-Order + 배경 인페인팅)</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>2. 애니메이션 &amp; VTuber 캐릭터 RGBA 파츠 분할 (Live2D 대응)</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>3. 라이브 텍스트 &amp; HEX 컬러 고정 레이어드 편집 가능 SVG</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>4. 깔끔한 투명 PNG 누끼 &amp; 2D 게임 스프라이트</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

전체 API 파라미터 및 주의사항: [data/layering-recipes.ko.md](./data/layering-recipes.ko.md)

## 캐릭터, Live2D & VTuber 리깅

> 추출한 캐릭터 파츠를 라이브 아바타로 전환해 보세요: [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) 또는 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) 사용하기.

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/cases/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: API 호출 2회(약 $1, 3분)로 캐릭터를 17개 RGBA 레이어로 분할해 2.5D 자동 리깅에 활용합니다. (@rickye55)" width="100%" /></a><br />
      <strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · <a href="https://x.com/i/status/2130463088210047455">원글</a> · <a href="./cases/rickye55-047455.md">자세히 (EN)</a><br />
      API 호출 2회(약 $1, 3분)로 캐릭터를 17개 RGBA 레이어로 분할해 2.5D 자동 리깅에 활용합니다.<br />
      <sub>17 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/cases/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: KomaRig 오픈소스 툴로 평면 일러스트를 2D Live2D 리깅용 10개 RGBA 파츠로 분할합니다. (@iamai_omni)" width="100%" /></a><br />
      <strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">원글</a> · <a href="./cases/iamai-omni-592842.md">자세히 (EN)</a><br />
      KomaRig 오픈소스 툴로 평면 일러스트를 2D Live2D 리깅용 10개 RGBA 파츠로 분할합니다.<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/cases/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: 애니메이션 일러스트를 독립 파츠로 분리해 Antigravity에서 165 FPS Live2D 리그를 구축합니다. (@sonic0828)" width="100%" /></a><br />
      <strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">원글</a> · <a href="./cases/sonic0828-856208.md">자세히 (EN)</a><br />
      애니메이션 일러스트를 독립 파츠로 분리해 Antigravity에서 165 FPS Live2D 리그를 구축합니다.<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/cases/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: 캐릭터 시트를 47개 파츠 리그로 분해해 ARKit 트래킹 기반의 제로 SDK WebGL2 Live2D 스튜디오를 구현합니다. (@misakagogogo)" width="100%" /></a><br />
      <strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · <a href="https://x.com/i/status/2130546112713179347">원글</a> · <a href="./cases/misakagogogo-179347.md">자세히 (EN)</a><br />
      캐릭터 시트를 47개 파츠 리그로 분해해 ARKit 트래킹 기반의 제로 SDK WebGL2 Live2D 스튜디오를 구현합니다.<br />
      <sub>47-part rig · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/cases/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: API로 #FF00FF 마젠타 배경 위 14개 파츠를 생성해 18레이어 Live2D PSD로 키잉하고 Python으로 애니메이션합니다. (@momotomo1)" width="100%" /></a><br />
      <strong>@momotomo1</strong> · 🎬 · ❤️ 260 · <a href="https://x.com/i/status/2130579862339584113">원글</a> · <a href="./cases/momotomo1-584113.md">자세히 (EN)</a><br />
      API로 #FF00FF 마젠타 배경 위 14개 파츠를 생성해 18레이어 Live2D PSD로 키잉하고 Python으로 애니메이션합니다.<br />
      <sub>18 layers · background-inpaint, psd-export, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/cases/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: API 없이 Gemini Task만으로 애니메이션 고양이 소녀 일러스트를 Live2D 스타일 아바타로 변환합니다. (@tetumemo)" width="100%" /></a><br />
      <strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">원글</a> · <a href="./cases/tetumemo-809204.md">자세히 (EN)</a><br />
      API 없이 Gemini Task만으로 애니메이션 고양이 소녀 일러스트를 Live2D 스타일 아바타로 변환합니다.<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/cases/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: NB3 레이어 분할, FFT 배치, 스프링 물리를 적용한 SDK 없는 오픈소스 WebGL Live2D 뷰어입니다. (@kumi0708)" width="100%" /></a><br />
      <strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">원글</a> · <a href="./cases/kumi0708-505825.md">자세히 (EN)</a><br />
      NB3 레이어 분할, FFT 배치, 스프링 물리를 적용한 SDK 없는 오픈소스 WebGL Live2D 뷰어입니다.<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/cases/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: 스텐실 눈 마스크가 적용된 120 FPS WebGL Live2D 뷰어용으로 일러스트를 16개 파츠로 분할합니다. (@GeekCatX)" width="100%" /></a><br />
      <strong>@GeekCatX</strong> · 🎬 · <a href="https://x.com/i/status/2130587677577843025">원글</a> · <a href="./cases/geekcatx-843025.md">자세히 (EN)</a><br />
      스텐실 눈 마스크가 적용된 120 FPS WebGL Live2D 뷰어용으로 일러스트를 16개 파츠로 분할합니다.<br />
      <sub>16 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/cases/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: 수작업 없이 고래 마스코트를 자동 분할·인페인팅해 인터랙티브 웹 리그로 만드는 Live2D 파이프라인입니다. (@evanpunk2077)" width="100%" /></a><br />
      <strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">원글</a> · <a href="./cases/evanpunk2077-846843.md">자세히 (EN)</a><br />
      수작업 없이 고래 마스코트를 자동 분할·인페인팅해 인터랙티브 웹 리그로 만드는 Live2D 파이프라인입니다.<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/cases/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: 2.5D 고개 돌리기 리깅을 위해 Z-order로 정렬된 6개의 1024px RGBA 레이어가 담긴 단일 멀티 레이어 SVG를 생성합니다. (@Jaciezyt)" width="100%" /></a><br />
      <strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">원글</a> · <a href="./cases/jaciezyt-415445.md">자세히 (EN)</a><br />
      2.5D 고개 돌리기 리깅을 위해 Z-order로 정렬된 6개의 1024px RGBA 레이어가 담긴 단일 멀티 레이어 SVG를 생성합니다.<br />
      <sub>editable-svg, rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/cases/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: Live2D 물리 효과와 9레이어 3D X-ray 슬라이스 뷰를 결합한 오픈소스 제로 의존성 WebGL 듀얼 모드 앱입니다. (@QloveDudu)" width="100%" /></a><br />
      <strong>@QloveDudu</strong> · 🎬 · <a href="https://x.com/i/status/2130541356023988608">원글</a> · <a href="./cases/qlovedudu-988608.md">자세히 (EN)</a><br />
      Live2D 물리 효과와 9레이어 3D X-ray 슬라이스 뷰를 결합한 오픈소스 제로 의존성 WebGL 듀얼 모드 앱입니다.<br />
      <sub>9 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/cases/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: 사진에서 4프레임 1024x256 RGBA 스프라이트 시트와 JSON 아틀라스를 생성합니다(1K 이미지당 약 $0.0336). (@Densitylucky)" width="100%" /></a><br />
      <strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">원글</a> · <a href="./cases/densitylucky-828657.md">자세히 (EN)</a><br />
      사진에서 4프레임 1024x256 RGBA 스프라이트 시트와 JSON 아틀라스를 생성합니다(1K 이미지당 약 $0.0336).<br />
      <sub>rgba-layers, transparent-png, background-inpaint</sub>
    </td>
  </tr>
</table>

## 포스터, 이커머스 & 디자인 레이어

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/cases/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: 제품 패키지를 투명 레이어로 분해해 인쇄된 그래픽을 개별 선택하고 회전시킵니다. (@javilopen)" width="100%" /></a><br />
      <strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">원글</a> · <a href="./cases/javilopen-440205.md">자세히 (EN)</a><br />
      제품 패키지를 투명 레이어로 분해해 인쇄된 그래픽을 개별 선택하고 회전시킵니다.<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/cases/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: 광고 포스터를 캐릭터, 소품, 재구성된 배경이 포함된 드래그 가능한 Figma 레이어 트리로 분할합니다. (@TheMattBerman)" width="100%" /></a><br />
      <strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">원글</a> · <a href="./cases/themattberman-187577.md">자세히 (EN)</a><br />
      광고 포스터를 캐릭터, 소품, 재구성된 배경이 포함된 드래그 가능한 Figma 레이어 트리로 분할합니다.<br />
      <sub>rgba-layers, background-inpaint, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/cases/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: 4턴 광고 테스트: #EA580C 컬러와 1817x2272 Figma 캔버스 정렬은 고정했으나 GIF 해상도는 360p로 저하됩니다. (@egao_dene)" width="100%" /></a><br />
      <strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">원글</a> · <a href="./cases/egao-dene-932356.md">자세히 (EN)</a><br />
      4턴 광고 테스트: #EA580C 컬러와 1817x2272 Figma 캔버스 정렬은 고정했으나 GIF 해상도는 360p로 저하됩니다.<br />
      <sub>hex-font, transparent-png, rgba-layers</sub>
    </td>
  </tr>
</table>

## 2.5D, 3D 씬 & 게임 환경

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/cases/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: 공원 씬을 5개의 Depth 레이어로 분리해 아키텍처 격리, 리라이팅, 깊이 순서 재정렬을 수행합니다. (@koraykv)" width="100%" /></a><br />
      <strong>@koraykv</strong> · 🎬 · ❤️ 701 · <a href="https://x.com/i/status/2130359160021934543">원글</a> · <a href="./cases/koraykv-934543.md">자세히 (EN)</a><br />
      공원 씬을 5개의 Depth 레이어로 분리해 아키텍처 격리, 리라이팅, 깊이 순서 재정렬을 수행합니다.<br />
      <sub>5 layers · depth-normal, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/cases/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: 제품 사진을 레이어로 분리한 뒤 Claude로 조합해 멀티 플레인 스크롤 패럴랙스 웹 디자인을 만듭니다. (@nateherk)" width="100%" /></a><br />
      <strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">원글</a> · <a href="./cases/nateherk-121108.md">자세히 (EN)</a><br />
      제품 사진을 레이어로 분리한 뒤 Claude로 조합해 멀티 플레인 스크롤 패럴랙스 웹 디자인을 만듭니다.<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/cases/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: 60fps 브라우저 레이마칭 리라이팅을 위한 픽셀 정렬 레이어, Depth, Normal 맵을 생성합니다. (@sunset_evm)" width="100%" /></a><br />
      <strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">원글</a> · <a href="./cases/sunset-evm-609756.md">자세히 (EN)</a><br />
      60fps 브라우저 레이마칭 리라이팅을 위한 픽셀 정렬 레이어, Depth, Normal 맵을 생성합니다.<br />
      <sub>rgba-layers, depth-normal</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/cases/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: NB3로 모든 평면을 투명 이미지로 내보내 멀티 레이어 패럴랙스 씬을 구축합니다. (@davidpham_vh)" width="100%" /></a><br />
      <strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">원글</a> · <a href="./cases/davidpham-vh-558372.md">자세히 (EN)</a><br />
      NB3로 모든 평면을 투명 이미지로 내보내 멀티 레이어 패럴랙스 씬을 구축합니다.<br />
      <sub>transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/cases/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: NB3 Depth 레이어를 활용해 전경 보케 디포커스가 점진적으로 들어가는 레이어드 3D 푸시인 영상을 제작합니다. (@Alpha_Cat)" width="100%" /></a><br />
      <strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">원글</a> · <a href="./cases/alpha-cat-726773.md">자세히 (EN)</a><br />
      NB3 Depth 레이어를 활용해 전경 보케 디포커스가 점진적으로 들어가는 레이어드 3D 푸시인 영상을 제작합니다.<br />
      <sub>Core Case</sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## 레이어링 기법, 데모 & 워크플로우

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/cases/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind 런칭 데모: 오브젝트 분리, 씬 레이어 분할, 알파 채널 배경 내보내기. (@GoogleDeepMind)" width="100%" /></a><br />
      <strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">원글</a> · <a href="./cases/googledeepmind-845824.md">자세히 (EN)</a><br />
      GoogleDeepMind 런칭 데모: 오브젝트 분리, 씬 레이어 분할, 알파 채널 배경 내보내기.<br />
      <sub>rgba-layers, transparent-png, multi-turn</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/cases/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: 단일 이미지를 배경·오브젝트·텍스트 레이어로 분리하며 인페인팅, SVG, HEX/폰트 제어를 지원합니다. (@GoogleAI)" width="100%" /></a><br />
      <strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">원글</a> · <a href="./cases/googleai-088108.md">자세히 (EN)</a><br />
      단일 이미지를 배경·오브젝트·텍스트 레이어로 분리하며 인페인팅, SVG, HEX/폰트 제어를 지원합니다.<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/cases/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: 레이어 분해, 하드 마스크, 라이브 SVG, 스케치에서 Blender 3D 램프로 이어지는 워크플로우를 다룹니다. (@googledevs)" width="100%" /></a><br />
      <strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">원글</a> · <a href="./cases/googledevs-170655.md">자세히 (EN)</a><br />
      레이어 분해, 하드 마스크, 라이브 SVG, 스케치에서 Blender 3D 램프로 이어지는 워크플로우를 다룹니다.<br />
      <sub>rgba-layers, background-inpaint, hard-mask</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/cases/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Higgsfield 통합 데모: 레이어 분해, 마스크, 투명도, HEX/폰트 편집을 지원합니다. (@higgsfield)" width="100%" /></a><br />
      <strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">원글</a> · <a href="./cases/higgsfield-858828.md">자세히 (EN)</a><br />
      Higgsfield 통합 데모: 레이어 분해, 마스크, 투명도, HEX/폰트 편집을 지원합니다.<br />
      <sub>rgba-layers, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/cases/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 인페인팅 포함 20레이어 분리, 알파 PNG, 레이어드 SVG, UV 맵을 다룬 475건의 게임 아트 테스트입니다. (@photonstorm)" width="100%" /></a><br />
      <strong>@photonstorm</strong> · 🎬 · ❤️ 303 · <a href="https://x.com/i/status/2130348942789390559">원글</a> · <a href="./cases/photonstorm-390559.md">자세히 (EN)</a><br />
      인페인팅 포함 20레이어 분리, 알파 PNG, 레이어드 SVG, UV 맵을 다룬 475건의 게임 아트 테스트입니다.<br />
      <sub>20 layers · rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/cases/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: 평면 축구 사진을 깔끔한 배경 채우기가 적용된 픽셀 정렬 투명 레이어로 변환합니다. (@lloydhightower)" width="100%" /></a><br />
      <strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">원글</a> · <a href="./cases/lloydhightower-540252.md">자세히 (EN)</a><br />
      평면 축구 사진을 깔끔한 배경 채우기가 적용된 픽셀 정렬 투명 레이어로 변환합니다.<br />
      <sub>transparent-png, rgba-layers, background-inpaint</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/cases/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: 3레이어 SVG 분해, 투명 PNG, 마스크 기반 편집을 다루는 Google Cloud API 가이드입니다. (@GoogleCloudTech)" width="100%" /></a><br />
      <strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">원글</a> · <a href="./cases/googlecloudtech-866778.md">자세히 (EN)</a><br />
      3레이어 SVG 분해, 투명 PNG, 마스크 기반 편집을 다루는 Google Cloud API 가이드입니다.<br />
      <sub>rgba-layers, transparent-png, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/cases/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: 도쿄 거리 씬을 투명 배경을 가진 개별 오브젝트 레이어로 분할합니다. (@nikhilbhima)" width="100%" /></a><br />
      <strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">원글</a> · <a href="./cases/nikhilbhima-375457.md">자세히 (EN)</a><br />
      도쿄 거리 씬을 투명 배경을 가진 개별 오브젝트 레이어로 분할합니다.<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/cases/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: 이미지를 생성하고 에디터 내 &quot;convert to layers&quot; 기능으로 멀티 레이어 분리를 실행합니다. (@kristofcreative)" width="100%" /></a><br />
      <strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">원글</a> · <a href="./cases/kristofcreative-081189.md">자세히 (EN)</a><br />
      이미지를 생성하고 에디터 내 &quot;convert to layers&quot; 기능으로 멀티 레이어 분리를 실행합니다.<br />
      <sub>rgba-layers</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/cases/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: NB3 레이어 분할과 단일 요소 편집 기능을 Google Pics, Docs, Slides, Drive에 통합합니다. (@ChanduThota)" width="100%" /></a><br />
      <strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">원글</a> · <a href="./cases/chanduthota-686676.md">자세히 (EN)</a><br />
      NB3 레이어 분할과 단일 요소 편집 기능을 Google Pics, Docs, Slides, Drive에 통합합니다.<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/cases/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: 3~6개 정렬 PNG 레이어, Depth 맵, 하드 마스크, 누끼(Cutout), 레이어드 SVG를 다룬 12가지 기능 쇼케이스입니다. (@crlaze)" width="100%" /></a><br />
      <strong>@crlaze</strong> · 🎬 · ❤️ 102 · <a href="https://x.com/i/status/2130365831267979384">원글</a> · <a href="./cases/crlaze-979384.md">자세히 (EN)</a><br />
      3~6개 정렬 PNG 레이어, Depth 맵, 하드 마스크, 누끼(Cutout), 레이어드 SVG를 다룬 12가지 기능 쇼케이스입니다.<br />
      <sub>3–6 aligned PNG layers · multi-turn, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/cases/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: 무료 티어 테스트: 자전거 색상 변경, 포스터 폰트 유지, 투명 PNG 레이어(바퀴살 포함) 내보내기. (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">원글</a> · <a href="./cases/direkturcrypto-638301.md">자세히 (EN)</a><br />
      무료 티어 테스트: 자전거 색상 변경, 포스터 폰트 유지, 투명 PNG 레이어(바퀴살 포함) 내보내기.<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/cases/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: 네이티브 투명도, 레이어 분할, 누끼, 하드 마스크, 레이어드 SVG를 강조한 런칭 데모입니다. (@JackWoth98)" width="100%" /></a><br />
      <strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">원글</a> · <a href="./cases/jackwoth98-064309.md">자세히 (EN)</a><br />
      네이티브 투명도, 레이어 분할, 누끼, 하드 마스크, 레이어드 SVG를 강조한 런칭 데모입니다.<br />
      <sub>transparent-png, rgba-layers, hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/cases/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: 관람차 하늘 위의 손글씨 낙서 주석으로 특정 레이어 타겟 편집을 트리거합니다. (@JangXiin)" width="100%" /></a><br />
      <strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">원글</a> · <a href="./cases/jangxiin-521376.md">자세히 (EN)</a><br />
      관람차 하늘 위의 손글씨 낙서 주석으로 특정 레이어 타겟 편집을 트리거합니다.<br />
      <sub>hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/cases/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: Google 무료 티어 2분 워크스루: 오브젝트 색상 변경, 텍스트 교체, 투명 레이어 내보내기. (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">원글</a> · <a href="./cases/direkturcrypto-187637.md">자세히 (EN)</a><br />
      Google 무료 티어 2분 워크스루: 오브젝트 색상 변경, 텍스트 교체, 투명 레이어 내보내기.<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/cases/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: 《가나가와 해변의 높은 파도 아래》 7레이어 분할로 4개 모델을 벤치마크했으며, NB3만 실제 2K 알파 PNG 7장을 출력했습니다. (@yangleiocx3)" width="100%" /></a><br />
      <strong>@yangleiocx3</strong> · 🎬 · <a href="https://x.com/i/status/2130518218468987061">원글</a> · <a href="./cases/yangleiocx3-987061.md">자세히 (EN)</a><br />
      《가나가와 해변의 높은 파도 아래》 7레이어 분할로 4개 모델을 벤치마크했으며, NB3만 실제 2K 알파 PNG 7장을 출력했습니다.<br />
      <sub>7 layers · transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/cases/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: 원클릭 레이어 분할, 배경 인페인팅, 8K 업스케일, 레이어드 SVG를 보여주는 NB3 + Neon 데모입니다. (@Survivors492814)" width="100%" /></a><br />
      <strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">원글</a> · <a href="./cases/survivors492814-725915.md">자세히 (EN)</a><br />
      원클릭 레이어 분할, 배경 인페인팅, 8K 업스케일, 레이어드 SVG를 보여주는 NB3 + Neon 데모입니다.<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/cases/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: 레이어 분해, 레이어드 SVG, 마스크, 8K를 지원하는 오픈소스 스타터 리포지토리(TS, Python, REST)입니다. (@dextune)" width="100%" /></a><br />
      <strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">원글</a> · <a href="./cases/dextune-609663.md">자세히 (EN)</a><br />
      레이어 분해, 레이어드 SVG, 마스크, 8K를 지원하는 오픈소스 스타터 리포지토리(TS, Python, REST)입니다.<br />
      <sub>rgba-layers, editable-svg, hard-mask</sub>
    </td>
  </tr>
</table>

## 자주 묻는 질문 (FAQ)

### Nano Banana 3(`gemini-nano-banana-3`)의 이미지 레이어 분리는 어떻게 작동하나요?

단일 평면 이미지를 뒤에서 앞 순서(Z-order)로 정렬된 3~6개의 전체 캔버스 픽셀 정렬 RGBA PNG 레이어로 분리합니다. Layer 0은 인페인팅으로 채워진 불투명 배경이며, 이후 레이어에 투명 배경의 전경 피사체와 텍스트가 분리됩니다. 가려진 영역 복원 품질을 높이기 위해 `thinking_level: "high"` 설정이 권장됩니다.

### Nano Banana 3로 애니메이션 캐릭터 그림 레이어 분리 및 Live2D / VTuber 파츠 분리를 하려면 어떻게 하나요?

2K 해상도에서 제자리(in-place) RGBA 파츠 분리를 사용하세요(약 50px의 불투명 목 연장부가 포함된 얼굴 베이스, 별도의 감은 눈 레이어, 앞머리/뒷머리 분리). 커뮤니티 데모에서는 WebGL Live2D 리깅을 위해 10~25개 이상(최대 47개 파츠)으로 Live2D 파츠 분리를 수행한 사례가 있습니다. 분리한 파츠는 [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) 또는 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)에서 바로 아바타로 만들 수 있습니다.

### 가짜 체커보드 배경 없이 진짜 투명 PNG를 생성하려면 어떻게 해야 하나요?

API 파라미터에 `response_format.background: "transparent"` 및 `mime_type: "image/png"`를 설정하세요. 프롬프트에 `checkerboard`, `transparent grid`, `white background` 같은 단어를 넣으면 모델이 격자 무늬를 직접 그리거나 흰색 테두리가 남으므로 절대 사용하지 마세요.

### Nano Banana 3에서 편집 가능한 SVG 레이어나 PSD / PPTX 파일을 내보낼 수 있나요?

네, 편집 가능한 SVG는 단일 턴 `task: "svg_layering"`을 통해 그룹화된 SVG 레이어, 편집 가능한 `<text>` 노드, 정확한 `#HEX` 색상으로 출력할 수 있습니다. PSD 또는 편집 가능한 PPTX 슬라이드가 필요하다면 NB3 RGBA 레이어를 위 목록의 `scumble-app/scumble`(PSD) 및 `BAIKEMARK/happy-figure-edit`(SVG/PPTX) 같은 오픈소스 도구와 함께 사용하세요.

### Nano Banana 3 이미지 레이어 분리 작업의 지원 해상도와 API 비용은 어느 정도인가요?

네이티브 1K 및 2K 생성을 지원하며, 텍스트 프롬프트 없이 `task: "upscale"`로 최대 4K/8K까지 업스케일링할 수 있습니다. Google은 1K 가격 등급이 Nano Banana 2.1과 동일하다고 발표했으며, 커뮤니티 API 벤치마크 기준 1K 이미지당 약 $0.0336, 다중 요청 기반 17레이어 2K 캐릭터 그림 레이어 분리 전체 비용은 약 $1 수준으로 보고되었습니다.

## Google 공식 레퍼런스

- [Gemini Nano Banana 3 모델 카드](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — gemini-nano-banana-3의 기능, 제한 사항, 요금을 정리한 공식 AI Studio 모델 카드입니다.
- [Gemini API 이미지 생성 가이드](https://aistudio.google.com/docs/image-generation) — 투명 RGBA 출력, 레이어 분해, svg_layering, 하드 마스크, 업스케일링을 다루는 공식 Gemini API 문서입니다.
- [Nano Banana 3 개발자 가이드 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Interactions API 파라미터, 레이어링용 thinking_level, 멀티턴 워크플로우를 상세히 설명하는 Google Cloud 개발자 가이드입니다.
- [Nano Banana 완벽 프롬프팅 가이드](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — 타이포그래피, HEX 컬러 고정, 오브젝트 분리, 배경 아티팩트 방지를 위한 공식 프롬프팅 베스트 프랙티스입니다.
- [Nano Banana 3 출시 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — 네이티브 레이어링, 고밀도 시각 인지, 8K 지원을 갖춘 Nano Banana 3를 소개하는 Google 공식 블로그 포스트입니다.
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Nano Banana 3의 이미지 생성 및 레이어링을 활용한 에이전틱 워크플로우를 다루는 Antigravity 발표 글입니다.
- [Google Gemini Cookbook: Nano Banana 시작하기](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Colab에서 바로 실행할 수 있는 Nano Banana 이미지 생성·편집용 공식 Jupyter 노트북 퀵스타트입니다.
- [Gemini API 이미지 생성 문서 (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — AI Studio 이미지 생성 문서로 리다이렉트되는 공식 ai.google.dev 진입점입니다.

## 크레딧 & 게시 중단 요청

소개된 모든 작업물의 저작권은 각 크리에이터(`@author`)와 오픈소스 메인테이너에게 있으며, 모든 항목에 원작자 표기와 출처 링크를 제공합니다. 본인의 작업물을 수정하거나 삭제하고 싶으시다면 이슈를 열어 주세요.

## 라이선스

[MIT License](./LICENSE)에 따라 배포됩니다.
