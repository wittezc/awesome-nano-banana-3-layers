[English](./layering-recipes.md) · [简体中文](./layering-recipes.zh-CN.md) · **日本語** · [한국어](./layering-recipes.ko.md) · [Português (BR)](./layering-recipes.pt-BR.md) · [Español](./layering-recipes.es.md) · [Français](./layering-recipes.fr.md) · [Deutsch](./layering-recipes.de.md)

# Nano Banana 3 レイヤー分解プロンプトレシピ

Google 公式開発者ドキュメント（`gemini-nano-banana-3` Interactions API）およびコミュニティで検証済みのワークフローから抽出した、実用向けの 4 つのテンプレートです。そのままコピーして用途に合わせて調整してください。

---

## 1. ポスター・EC バナーの 4 層分解（Z 順 + 背景インペインティング）

**用途：** ポスター、EC サイトのヒーロー画像、プロモーション用ビジュアルを、1 回の処理でキャンバス位置合わせ済みの 4 つの RGBA レイヤーに分割します。背景差し替え（Layer 0 Swap）や Web・デザインツールでの 2.5D パララックス合成にそのまま使えます。

### 主な API パラメータ
- `generation_config.thinking_level`: `"high"`（複数レイヤーの空間配置計画には高い思考深度が必要です）
- `response_format.background`: デフォルトのまま、または `"auto"`（マルチレイヤー分解リクエスト全体に対して完全透過を強制しないでください。Layer 0 の背景が失われてしまいます）
- `response_format.mime_type`: `"image/png"`

### コピペ用プロンプト

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### 注意点 & ベストプラクティス
- 必ず `full-canvas registered` と `do not re-center, enlarge, or crop any layer` を含めてください。この制約がないと、モデルが切り抜いた被写体を自動で中央配置・拡大してしまい、ピクセル単位の位置合わせ合成が崩れます。
- Layer 0 には `fully inpainted background with all foreground ... removed` と明記し、手前の要素で隠れていた背景領域がきれいに補完されるようにしてください。

---

## 2. アニメ・VTuber キャラクターの RGBA パーツ分割（Live2D 対応）

**用途：** アニメイラストや VTuber の立ち絵を、WebGL や Live2D のボーン／デフォーマリギングにそのまま使える位置合わせ済みの透過 RGBA パーツに分割します。

### 主な API パラメータ
- `response_format.background`: `"transparent"`（単一パーツのその場分割、または `previous_interaction_id` を用いたマルチターン抽出時に指定）
- `response_format.image_size`: `"2K"`（髪の毛先、まつ毛、顔の細部ディテールを保持します）
- `generation_config.thinking_level`: `"high"`

### コピペ用プロンプト（インプレース・パーツ抽出）

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### 注意点 & ベストプラクティス
- **首の隙間を防ぐ：** 首の上端を半透明にフェードさせたりぼかしたり（フェザー処理）しないでください。顎のラインの後ろ側へ不透明な首パーツを約 50px 上方向に伸ばしておくことで、頭を回転させたときに隙間が見えるのを防げます。
- **閉じ目レイヤーのクロスフェード：** メッシュ変形だけで目を閉じさせるよりも、同じ座標に独立した閉じ目レイヤーを生成し、開閉度 `[0.18, 0.56]` の範囲で開き目レイヤーとクロスフェードさせる方がはるかに自然な仕上がりになります。
- **エッジのデスピル（色滲み除去）：** グリーンバック（例：`#00FF00`）からパーツを抽出する場合は、後処理で RGB エッジブリードとグリーンデスピルを組み合わせ、暗いフリンジや緑色の縁取りを除去してください。

---

## 3. 編集可能なテキスト＆HEX 固定付きレイヤー化 SVG

**用途：** 生きた `<text>` ノードと正確なブランドカラーを保持したまま、編集可能なベクターポスター、SaaS アーキテクチャ図、ブランドアセットを書き出します。

### 主な API パラメータ
- `generation_config.image_config.task`: `"svg_layering"`（注意：`svg_layering` は **シングルターン** のリクエストが必須です）
- `generation_config.thinking_level`: `"medium"` または `"high"`
- `response_format.mime_type`: `"image/svg+xml"`、または `svg_layering` と組み合わせた標準画像フォーマット

### コピペ用プロンプト

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### 注意点 & ベストプラクティス
- `task: "svg_layering"` を使用する際は、`previous_interaction_id` を使ったマルチターン呼び出しを**繋がないでください**。色を確定する前にレイアウトを詰めたい場合は、通常のマルチターンモードでレイアウト探索を終えてから、シングルターンで正確な `#HEX` 値、引用符付きの文言、フォント名を指定してください。
- フォトリアルなライティング、フィルムグレイン、複雑なグラデーションの指定は避けてください。SVG 内にラスター画像が埋め込まれたり、ベクターパスが細かく分断されたりする原因になります。

---

## 4. クリーンな透過 PNG 切り抜き & 2D ゲームスプライト

**用途：** 白やグレーの縁取り（フリンジ）が一切ない純粋なアルファチャンネルが求められる、ゲームの 2D スプライトシート、UI アイコン、スタンプ、スライド／Web 用コラージュ素材。

### 主な API パラメータ
- `response_format.background`: `"transparent"`（透過制御は API パラメータに任せ、プロンプト内では背景について**一切記述しない**でください）
- `response_format.mime_type`: `"image/png"`
- `response_format.aspect_ratio`: 必要に応じて指定（例：`"1:1"` や `"16:9"`）。プロンプト内に解像度やアスペクト比を書かないでください

### コピペ用プロンプト

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### 注意点 & ベストプラクティス（NG ワードリスト）
- **`checkerboard`、`transparent grid`、`chessboard` は絶対に使わない：** モデルが文字通り白・黒・グレーの市松模様を PNG のピクセルとして描き込んでしまいます。
- **背景環境や単色背景を一切記述しない**（`on a white background`、`studio backdrop`、`minimalist room` など）：背景を描写すると、被写体の輪郭に沿って半透明の色滲みが発生し、アルファ抜きの品質が低下します。
- **`task: "upscale"` リクエストにはテキストプロンプトを付けない：** 透過アセットを 4K/8K にアップスケールする際は画像入力のみを渡し、`aspect_ratio` は省略してください。テキストを含めると `400` エラーになります。また、画像出力が途中で切れる原因になるため `max_output_tokens` の設定も避けてください。
