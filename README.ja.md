<div align="center">

🌐 [English](./README.md) · [简体中文](./README.zh-CN.md) · **日本語** · [한국어](./README.ko.md) · [Português (BR)](./README.pt-BR.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — AIでイラストをレイヤー分けした実例

<img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="100%" />

Google Nano Banana 3（`gemini-nano-banana-3`）を使った AI レイヤー分け（レイヤー分割）、ピクセル単位で一致した透過 PNG（RGBA）抽出、編集可能な SVG 生成の実例を詳しく解説。コミュニティ検証済みのイラスト パーツ分け・Live2D パーツ分けレシピや API 設定をまとめています。

[![GitHub stars](https://img.shields.io/github/stars/wittezc/awesome-nano-banana-3-layers?style=social)](https://github.com/wittezc/awesome-nano-banana-3-layers/stargazers) ![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**ライブデモを試す：** [🎨 Scumble](https://scumble-app.github.io/scumble/) · [🧊 PlayBanana3](https://xikhar.github.io/playbanana3/) · [🎭 Live2D Playground](https://vitasid57.github.io/nanobanana3-live2d-playground/) · [🎮 HD-2D Pipeline](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/)

**クイックジャンプ：** [厳選6選](#注目のレイヤー分け実例厳選6選) · [キャラクター・イラスト パーツ分け・Live2D・VTuber (12)](#キャラクターイラスト-パーツ分けlive2dvtuber) · [ポスター・EC・デザイン用レイヤー (3)](#ポスターecデザイン用レイヤー) · [2.5D・3D シーン・ゲーム背景 (5)](#25d3d-シーンゲーム背景) · [レイヤー分けテクニック・デモ・ワークフロー (18)](#レイヤー分けテクニックデモワークフロー) · [ツール・デモ](#オープンソースのレイヤー分けツール--ライブデモ) · [プロンプトレシピ](#コピペで使えるレイヤー分けプロンプトレシピ) · [よくある質問](#よくある質問faq) · [公式ドキュメント](#google-公式リファレンス)

</div>

> [!TIP]
> レイヤー分けしたアニメイラストをそのまま動く VTuber / PNGTuber アバターにしたいですか？ [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)（または [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)）をお試しください。

## 注目のレイヤー分け実例（厳選6選）

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind 公式ローンチデモ：オブジェクトの切り抜き、シーンのレイヤー分割、透過背景での書き出し。 (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>GoogleDeepMind 公式ローンチデモ：オブジェクトの切り抜き、シーンのレイヤー分割、透過背景での書き出し。</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">投稿</a> · <a href="./cases/googledeepmind-845824.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: 1枚の画像を背景・オブジェクト・テキストレイヤーに分解し、インペインティング、SVG 化、HEX/フォント制御まで対応。 (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>1枚の画像を背景・オブジェクト・テキストレイヤーに分解し、インペインティング、SVG 化、HEX/フォント制御まで対応。</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">投稿</a> · <a href="./cases/googleai-088108.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: 2 回の API コール（約 $1・3 分）でキャラクターを 17 枚の RGBA レイヤーに分割し、2.5D 自動リギングを実現。 (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>2 回の API コール（約 $1・3 分）でキャラクターを 17 枚の RGBA レイヤーに分割し、2.5D 自動リギングを実現。</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">投稿</a> · <a href="./cases/rickye55-047455.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: 公園のシーンを 5 層の深度レイヤーに分離し、建築物の独立編集、リライティング、奥行き順の入れ替えを実現。 (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>公園のシーンを 5 層の深度レイヤーに分離し、建築物の独立編集、リライティング、奥行き順の入れ替えを実現。</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">投稿</a> · <a href="./cases/koraykv-934543.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: オープンソースツール KomaRig により、1枚のイラストを Live2D 用の 10 パーツ RGBA レイヤーに分割。 (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>オープンソースツール KomaRig により、1枚のイラストを Live2D 用の 10 パーツ RGBA レイヤーに分割。</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">投稿</a> · <a href="./cases/iamai-omni-592842.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: 商品パッケージを透過レイヤーに分解し、印刷されたグラフィックの選択や回転操作を可能に。 (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>商品パッケージを透過レイヤーに分解し、印刷されたグラフィックの選択や回転操作を可能に。</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">投稿</a> · <a href="./cases/javilopen-440205.md">詳細 (EN)</a></sub>
    </td>
  </tr>
</table>

## キャラクター・イラスト パーツ分け・Live2D・VTuber

> [!TIP]
> 抽出したキャラクターパーツを動くアバターに：[MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) または [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) を試す。

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: 2 回の API コール（約 $1・3 分）でキャラクターを 17 枚の RGBA レイヤーに分割し、2.5D 自動リギングを実現。 (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>2 回の API コール（約 $1・3 分）でキャラクターを 17 枚の RGBA レイヤーに分割し、2.5D 自動リギングを実現。</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">投稿</a> · <a href="./cases/rickye55-047455.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: オープンソースツール KomaRig により、1枚のイラストを Live2D 用の 10 パーツ RGBA レイヤーに分割。 (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>オープンソースツール KomaRig により、1枚のイラストを Live2D 用の 10 パーツ RGBA レイヤーに分割。</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">投稿</a> · <a href="./cases/iamai-omni-592842.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/thumbs/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: アニメイラストを独立したパーツに分割し、Antigravity 上で 165 FPS で動く Live2D リグを構築。 (@sonic0828)" width="100%" /></a><br />
      <a href="./cases/sonic0828-856208.md"><strong>アニメイラストを独立したパーツに分割し、Antigravity 上で 165 FPS で動く Live2D リグを構築。</strong></a><br />
      <sub><strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">投稿</a> · <a href="./cases/sonic0828-856208.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/thumbs/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: 三面図を 47 パーツのリグに分解し、SDK 不要の WebGL2 Live2D スタジオで ARKit トラッキングに対応。 (@misakagogogo)" width="100%" /></a><br />
      <a href="./cases/misakagogogo-179347.md"><strong>三面図を 47 パーツのリグに分解し、SDK 不要の WebGL2 Live2D スタジオで ARKit トラッキングに対応。</strong></a><br />
      <sub><strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · 47-part rig · <a href="https://x.com/i/status/2130546112713179347">投稿</a> · <a href="./cases/misakagogogo-179347.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/thumbs/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: API 経由で #FF00FF マゼンタ背景の 14 パーツを生成し、クロマキー抜きの 18 層 Live2D PSD として Python でアニメーション。 (@momotomo1)" width="100%" /></a><br />
      <a href="./cases/momotomo1-584113.md"><strong>API 経由で #FF00FF マゼンタ背景の 14 パーツを生成し、クロマキー抜きの 18 層 Live2D PSD として Python でアニメーション。</strong></a><br />
      <sub><strong>@momotomo1</strong> · 🎬 · ❤️ 260 · 18 layers · <a href="https://x.com/i/status/2130579862339584113">投稿</a> · <a href="./cases/momotomo1-584113.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/thumbs/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: API を使わず Gemini Task のみを使い、猫耳アニメイラストを Live2D 風アバターに変換。 (@tetumemo)" width="100%" /></a><br />
      <a href="./cases/tetumemo-809204.md"><strong>API を使わず Gemini Task のみを使い、猫耳アニメイラストを Live2D 風アバターに変換。</strong></a><br />
      <sub><strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">投稿</a> · <a href="./cases/tetumemo-809204.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/thumbs/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: NB3 レイヤー分割、FFT 配置、スプリング物理演算を用いた SDK 不要のオープンソース WebGL Live2D ビューア。 (@kumi0708)" width="100%" /></a><br />
      <a href="./cases/kumi0708-505825.md"><strong>NB3 レイヤー分割、FFT 配置、スプリング物理演算を用いた SDK 不要のオープンソース WebGL Live2D ビューア。</strong></a><br />
      <sub><strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">投稿</a> · <a href="./cases/kumi0708-505825.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/thumbs/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: イラストを 16 パーツに分割し、目のステンシルマスクを備えた 120 FPS の WebGL Live2D ビューアを構築。 (@GeekCatX)" width="100%" /></a><br />
      <a href="./cases/geekcatx-843025.md"><strong>イラストを 16 パーツに分割し、目のステンシルマスクを備えた 120 FPS の WebGL Live2D ビューアを構築。</strong></a><br />
      <sub><strong>@GeekCatX</strong> · 🎬 · 16 layers · <a href="https://x.com/i/status/2130587677577843025">投稿</a> · <a href="./cases/geekcatx-843025.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/thumbs/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: 手作業ゼロの Live2D パイプライン：クジラのマスコットを自動パーツ分割＆補完し、インタラクティブな Web リグに変換。 (@evanpunk2077)" width="100%" /></a><br />
      <a href="./cases/evanpunk2077-846843.md"><strong>手作業ゼロの Live2D パイプライン：クジラのマスコットを自動パーツ分割＆補完し、インタラクティブな Web リグに変換。</strong></a><br />
      <sub><strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">投稿</a> · <a href="./cases/evanpunk2077-846843.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/thumbs/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: 2.5D の首振りリギング向けに、Z 順で並んだ 1024px の RGBA レイヤー 6 層を含む単一のマルチレイヤー SVG を生成。 (@Jaciezyt)" width="100%" /></a><br />
      <a href="./cases/jaciezyt-415445.md"><strong>2.5D の首振りリギング向けに、Z 順で並んだ 1024px の RGBA レイヤー 6 層を含む単一のマルチレイヤー SVG を生成。</strong></a><br />
      <sub><strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">投稿</a> · <a href="./cases/jaciezyt-415445.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/thumbs/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: 依存関係ゼロのオープンソース WebGL デュアルモードアプリ：Live2D 物理演算と 9 層 3D X 線スライス表示に対応。 (@QloveDudu)" width="100%" /></a><br />
      <a href="./cases/qlovedudu-988608.md"><strong>依存関係ゼロのオープンソース WebGL デュアルモードアプリ：Live2D 物理演算と 9 層 3D X 線スライス表示に対応。</strong></a><br />
      <sub><strong>@QloveDudu</strong> · 🎬 · 9 layers · <a href="https://x.com/i/status/2130541356023988608">投稿</a> · <a href="./cases/qlovedudu-988608.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/thumbs/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: 写真から 4 フレームの 1024x256 RGBA スプライトシートと JSON アトラスを生成（1K 画像あたり約 $0.0336）。 (@Densitylucky)" width="100%" /></a><br />
      <a href="./cases/densitylucky-828657.md"><strong>写真から 4 フレームの 1024x256 RGBA スプライトシートと JSON アトラスを生成（1K 画像あたり約 $0.0336）。</strong></a><br />
      <sub><strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">投稿</a> · <a href="./cases/densitylucky-828657.md">詳細 (EN)</a></sub>
    </td>
  </tr>
</table>

## ポスター・EC・デザイン用レイヤー

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: 商品パッケージを透過レイヤーに分解し、印刷されたグラフィックの選択や回転操作を可能に。 (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>商品パッケージを透過レイヤーに分解し、印刷されたグラフィックの選択や回転操作を可能に。</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">投稿</a> · <a href="./cases/javilopen-440205.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/thumbs/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: 広告ポスターをキャラクター、小道具、再構築された背景を含むドラッグ可能な Figma レイヤーツリーに分解。 (@TheMattBerman)" width="100%" /></a><br />
      <a href="./cases/themattberman-187577.md"><strong>広告ポスターをキャラクター、小道具、再構築された背景を含むドラッグ可能な Figma レイヤーツリーに分解。</strong></a><br />
      <sub><strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">投稿</a> · <a href="./cases/themattberman-187577.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/thumbs/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: 4 ターンの広告制作テスト：#EA580C のカラー指定と 1817x2272 Figma キャンバスの位置合わせは厳守（GIF 出力時は 360p に低下）。 (@egao_dene)" width="100%" /></a><br />
      <a href="./cases/egao-dene-932356.md"><strong>4 ターンの広告制作テスト：#EA580C のカラー指定と 1817x2272 Figma キャンバスの位置合わせは厳守（GIF 出力時は 360p に低下）。</strong></a><br />
      <sub><strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">投稿</a> · <a href="./cases/egao-dene-932356.md">詳細 (EN)</a></sub>
    </td>
  </tr>
</table>

## 2.5D・3D シーン・ゲーム背景

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: 公園のシーンを 5 層の深度レイヤーに分離し、建築物の独立編集、リライティング、奥行き順の入れ替えを実現。 (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>公園のシーンを 5 層の深度レイヤーに分離し、建築物の独立編集、リライティング、奥行き順の入れ替えを実現。</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">投稿</a> · <a href="./cases/koraykv-934543.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/thumbs/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: 商品写真をレイヤー分割し、Claude で多層スクロール・パララックスの Web デザインへ組み上げ。 (@nateherk)" width="100%" /></a><br />
      <a href="./cases/nateherk-121108.md"><strong>商品写真をレイヤー分割し、Claude で多層スクロール・パララックスの Web デザインへ組み上げ。</strong></a><br />
      <sub><strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">投稿</a> · <a href="./cases/nateherk-121108.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/thumbs/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: ブラウザ上で 60fps のレイマーチング・リライティングを行うため、ピクセル一致したレイヤー、深度マップ、法線マップを生成。 (@sunset_evm)" width="100%" /></a><br />
      <a href="./cases/sunset-evm-609756.md"><strong>ブラウザ上で 60fps のレイマーチング・リライティングを行うため、ピクセル一致したレイヤー、深度マップ、法線マップを生成。</strong></a><br />
      <sub><strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">投稿</a> · <a href="./cases/sunset-evm-609756.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/thumbs/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: NB3 を使ってすべての平面を透過画像として書き出し、多層パララックスシーンを構築。 (@davidpham_vh)" width="100%" /></a><br />
      <a href="./cases/davidpham-vh-558372.md"><strong>NB3 を使ってすべての平面を透過画像として書き出し、多層パララックスシーンを構築。</strong></a><br />
      <sub><strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">投稿</a> · <a href="./cases/davidpham-vh-558372.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/thumbs/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: NB3 の深度レイヤーを活用し、手前のボケ感が徐々に強まる立体的な 3D プッシュイン動画を制作。 (@Alpha_Cat)" width="100%" /></a><br />
      <a href="./cases/alpha-cat-726773.md"><strong>NB3 の深度レイヤーを活用し、手前のボケ感が徐々に強まる立体的な 3D プッシュイン動画を制作。</strong></a><br />
      <sub><strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">投稿</a> · <a href="./cases/alpha-cat-726773.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## レイヤー分けテクニック・デモ・ワークフロー

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind 公式ローンチデモ：オブジェクトの切り抜き、シーンのレイヤー分割、透過背景での書き出し。 (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>GoogleDeepMind 公式ローンチデモ：オブジェクトの切り抜き、シーンのレイヤー分割、透過背景での書き出し。</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">投稿</a> · <a href="./cases/googledeepmind-845824.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: 1枚の画像を背景・オブジェクト・テキストレイヤーに分解し、インペインティング、SVG 化、HEX/フォント制御まで対応。 (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>1枚の画像を背景・オブジェクト・テキストレイヤーに分解し、インペインティング、SVG 化、HEX/フォント制御まで対応。</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">投稿</a> · <a href="./cases/googleai-088108.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/thumbs/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: レイヤー分解、ハードマスク、編集可能な SVG、手描きスケッチから Blender 3D ランプを作るワークフローを解説。 (@googledevs)" width="100%" /></a><br />
      <a href="./cases/googledevs-170655.md"><strong>レイヤー分解、ハードマスク、編集可能な SVG、手描きスケッチから Blender 3D ランプを作るワークフローを解説。</strong></a><br />
      <sub><strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">投稿</a> · <a href="./cases/googledevs-170655.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/thumbs/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Higgsfield 統合デモ：レイヤー分解、マスク生成、透過処理、HEX カラーおよびフォントの編集に対応。 (@higgsfield)" width="100%" /></a><br />
      <a href="./cases/higgsfield-858828.md"><strong>Higgsfield 統合デモ：レイヤー分解、マスク生成、透過処理、HEX カラーおよびフォントの編集に対応。</strong></a><br />
      <sub><strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">投稿</a> · <a href="./cases/higgsfield-858828.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/thumbs/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: ゲームアート向け 475 件の検証テスト：インペインティング付き 20 層分離、透過 PNG、レイヤー化 SVG、UV マップを網羅。 (@photonstorm)" width="100%" /></a><br />
      <a href="./cases/photonstorm-390559.md"><strong>ゲームアート向け 475 件の検証テスト：インペインティング付き 20 層分離、透過 PNG、レイヤー化 SVG、UV マップを網羅。</strong></a><br />
      <sub><strong>@photonstorm</strong> · 🎬 · ❤️ 303 · 20 layers · <a href="https://x.com/i/status/2130348942789390559">投稿</a> · <a href="./cases/photonstorm-390559.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/thumbs/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: サッカーの写真をピクセル単位で一致した透過レイヤーに変換し、背景もクリーンに補完。 (@lloydhightower)" width="100%" /></a><br />
      <a href="./cases/lloydhightower-540252.md"><strong>サッカーの写真をピクセル単位で一致した透過レイヤーに変換し、背景もクリーンに補完。</strong></a><br />
      <sub><strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">投稿</a> · <a href="./cases/lloydhightower-540252.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/thumbs/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Google Cloud API ガイド：3 層 SVG 分解、透過 PNG 出力、マスクベースの編集手法を解説。 (@GoogleCloudTech)" width="100%" /></a><br />
      <a href="./cases/googlecloudtech-866778.md"><strong>Google Cloud API ガイド：3 層 SVG 分解、透過 PNG 出力、マスクベースの編集手法を解説。</strong></a><br />
      <sub><strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">投稿</a> · <a href="./cases/googlecloudtech-866778.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/thumbs/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: 東京の街並みを透過背景付きの独立したオブジェクトレイヤーに分割。 (@nikhilbhima)" width="100%" /></a><br />
      <a href="./cases/nikhilbhima-375457.md"><strong>東京の街並みを透過背景付きの独立したオブジェクトレイヤーに分割。</strong></a><br />
      <sub><strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">投稿</a> · <a href="./cases/nikhilbhima-375457.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/thumbs/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: 画像を生成し、エディタ内の「レイヤーに変換」機能を使ってマルチレイヤーに分離。 (@kristofcreative)" width="100%" /></a><br />
      <a href="./cases/kristofcreative-081189.md"><strong>画像を生成し、エディタ内の「レイヤーに変換」機能を使ってマルチレイヤーに分離。</strong></a><br />
      <sub><strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">投稿</a> · <a href="./cases/kristofcreative-081189.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/thumbs/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: NB3 のレイヤー分割と単一要素編集を Google フォト、ドキュメント、スライド、ドライブに統合。 (@ChanduThota)" width="100%" /></a><br />
      <a href="./cases/chanduthota-686676.md"><strong>NB3 のレイヤー分割と単一要素編集を Google フォト、ドキュメント、スライド、ドライブに統合。</strong></a><br />
      <sub><strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">投稿</a> · <a href="./cases/chanduthota-686676.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/thumbs/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: 12 機能のショーケース：3〜6 層の位置合わせ済み PNG、深度マップ、ハードマスク、切り抜き、レイヤー化 SVG を紹介。 (@crlaze)" width="100%" /></a><br />
      <a href="./cases/crlaze-979384.md"><strong>12 機能のショーケース：3〜6 層の位置合わせ済み PNG、深度マップ、ハードマスク、切り抜き、レイヤー化 SVG を紹介。</strong></a><br />
      <sub><strong>@crlaze</strong> · 🎬 · ❤️ 102 · 3–6 aligned PNG layers · <a href="https://x.com/i/status/2130365831267979384">投稿</a> · <a href="./cases/crlaze-979384.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/thumbs/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: 無料枠での検証：自転車の色変更、ポスターフォントの保持、透過 PNG レイヤー（スポークまで分離）の書き出し。 (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-638301.md"><strong>無料枠での検証：自転車の色変更、ポスターフォントの保持、透過 PNG レイヤー（スポークまで分離）の書き出し。</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">投稿</a> · <a href="./cases/direkturcrypto-638301.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/thumbs/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: ローンチデモ：ネイティブ透過、レイヤー分割、切り抜き、ハードマスク、レイヤー化 SVG 出力をハイライト。 (@JackWoth98)" width="100%" /></a><br />
      <a href="./cases/jackwoth98-064309.md"><strong>ローンチデモ：ネイティブ透過、レイヤー分割、切り抜き、ハードマスク、レイヤー化 SVG 出力をハイライト。</strong></a><br />
      <sub><strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">投稿</a> · <a href="./cases/jackwoth98-064309.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/thumbs/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: 観覧車の空に手書きのメモ書き（スクリブル）を描き込むことで、狙った箇所だけをピンポイントでレイヤー編集。 (@JangXiin)" width="100%" /></a><br />
      <a href="./cases/jangxiin-521376.md"><strong>観覧車の空に手書きのメモ書き（スクリブル）を描き込むことで、狙った箇所だけをピンポイントでレイヤー編集。</strong></a><br />
      <sub><strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">投稿</a> · <a href="./cases/jangxiin-521376.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/thumbs/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: Google 無料枠での 2 分間ウォークスルー：オブジェクトの色変更、テキスト差し替え、透過レイヤーの書き出し。 (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-187637.md"><strong>Google 無料枠での 2 分間ウォークスルー：オブジェクトの色変更、テキスト差し替え、透過レイヤーの書き出し。</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">投稿</a> · <a href="./cases/direkturcrypto-187637.md">詳細 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/thumbs/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: 『富嶽三十六景 神奈川沖浪裏』の 7 層分割で 4 モデルを比較検証。純粋な 2K 透過 PNG を 7 枚出力できたのは NB3 のみ。 (@yangleiocx3)" width="100%" /></a><br />
      <a href="./cases/yangleiocx3-987061.md"><strong>『富嶽三十六景 神奈川沖浪裏』の 7 層分割で 4 モデルを比較検証。純粋な 2K 透過 PNG を 7 枚出力できたのは NB3 のみ。</strong></a><br />
      <sub><strong>@yangleiocx3</strong> · 🎬 · 7 layers · <a href="https://x.com/i/status/2130518218468987061">投稿</a> · <a href="./cases/yangleiocx3-987061.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/thumbs/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: NB3 + Neon デモ：ワンクリックのレイヤー分割、背景インペインティング、8K アップスケール、レイヤー化 SVG を実演。 (@Survivors492814)" width="100%" /></a><br />
      <a href="./cases/survivors492814-725915.md"><strong>NB3 + Neon デモ：ワンクリックのレイヤー分割、背景インペインティング、8K アップスケール、レイヤー化 SVG を実演。</strong></a><br />
      <sub><strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">投稿</a> · <a href="./cases/survivors492814-725915.md">詳細 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/thumbs/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: レイヤー分解、レイヤー化 SVG、マスク、8K 出力に対応したオープンソースのスターターリポジトリ（TS / Python / REST）。 (@dextune)" width="100%" /></a><br />
      <a href="./cases/dextune-609663.md"><strong>レイヤー分解、レイヤー化 SVG、マスク、8K 出力に対応したオープンソースのスターターリポジトリ（TS / Python / REST）。</strong></a><br />
      <sub><strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">投稿</a> · <a href="./cases/dextune-609663.md">詳細 (EN)</a></sub>
    </td>
  </tr>
</table>

## オープンソースのレイヤー分けツール & ライブデモ

| プロジェクト | カテゴリ | Stars | ライブデモ | 概要 |
| --- | --- | ---: | --- | --- |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [デモ](https://scumble-app.github.io/scumble/) | 編集するたびに色調を合わせたレイヤーとして保持し、PSD 書き出しにも対応するオープンソースのデスクトップ AI インペインティングエディタ。 |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [デモ](https://xikhar.github.io/playbanana3/) | Nano Banana 3 の深度・法線・セグメント・背景マップを用いてブラウザ上で 3D シーンを再構築するツール。 |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [デモ](https://vitasid57.github.io/nanobanana3-live2d-playground/) | NB3 の RGBA レイヤーで動作する、依存関係ゼロの WebGL Live2D および 9 層 3D クリスタル解剖プレイグラウンド。 |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | レイヤー化された AI 科学図解を編集可能な SVG/PPTX スライドに分解し、resvg によるピクセル差分 QA を実行。 |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [デモ](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | Nano Banana 3 を使ってアニメーション付きゲームスプライト GIF をワンショット生成する AI Studio アプリ。 |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | NB3 の RGBA レイヤー、SVG、マスク、8K 出力を網羅した、すぐ動かせる TypeScript / Python / REST スターター。 |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | 25 パーツの RGBA キャラクター抽出機能と、依存関係ゼロの WebGL2 Live2D 変形メッシュリグビューア。 |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | NB3 マップを活用して 1 枚の 2D 画像をリライティング可能な 2.5D シーンに変換する FastAPI + Three.js アプリ。 |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | 空間キャンバス、ノードワークフロー、レイヤースタジオ、スプライトゲームを備えたビルド不要のローカル NB3 ワークベンチ。 |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | NB3 の透過イラストからバックエンド不要のインタラクティブ e カードを生成する Antigravity Skill。 |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | NB3 の透過 PNG 切り抜き画像を使って、立体感のある 16:9 HTML テックプレゼンスライドを生成する Agent Skill。 |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [デモ](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | 1 枚の 2D コンセプトアートを Godot 4 / WebGL2 向けの 5 平面 HD-2D シーンに変換するパイプライン。 |

## コピペで使えるレイヤー分けプロンプトレシピ

以下のテンプレートを展開して、そのまま使えるプロンプトをコピーできます：

<details>
<summary><strong>1. ポスター・EC バナーの 4 層分解（Z 順 + 背景インペインティング）</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>2. アニメ・VTuber キャラクターの RGBA パーツ分割（Live2D 対応）</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>3. 編集可能なテキスト＆HEX 固定付きレイヤー化 SVG</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>4. クリーンな透過 PNG 切り抜き &amp; 2D ゲームスプライト</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

詳細な API パラメータと注意点： [data/layering-recipes.ja.md](./data/layering-recipes.ja.md)

## よくある質問（FAQ）

### Nano Banana 3（`gemini-nano-banana-3`）の画像レイヤー分けはどのような仕組みですか？

1枚のフラットな画像を、背面から前面への Z オーダーに沿って 3〜6 枚のフルキャンバス・ピクセル整合済み RGBA PNG レイヤーにレイヤー分け（レイヤー分割）します。Layer 0 が補完済みの実体背景となり、前景の被写体やテキストが透過レイヤーとして分離されます。オクルージョン補完の精度を高めるため、`thinking_level: "high"` の指定が推奨されています。

### Nano Banana 3 でアニメキャラクターをイラスト パーツ分け・Live2D / VTuber 用にレイヤー分けするには？

2K 解像度でインプレイス（元の位置のまま）の RGBA イラスト パーツ分けを行います。約 50px の塗りつぶし首延長を含む顔ベース、独立した閉じ目レイヤー、前髪・後ろ髪などを分離でき、コミュニティのデモでは WebGL Live2D リギング向けに 10〜25+ パーツ（最大 47 パーツ）の Live2D パーツ分け実績があります。分けたパーツは [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) や [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) ですぐに動くアバターにできます。

### 偽の市松模様（チェッカーボード）背景ではなく、本物の透過 PNG を生成する方法は？

API パラメータで `response_format.background: "transparent"` と `mime_type: "image/png"` を指定してください。プロンプト内に `checkerboard`、`transparent grid`、`white background` などの語句を書くと、背景に格子模様が描かれたり白いフチが残ったりするため厳禁です。

### Nano Banana 3 は編集可能な SVG レイヤーや PSD / PPTX ファイルを出力できますか？

編集可能な SVG については、シングルターンの `task: "svg_layering"` でグループ化された SVG レイヤー（編集可能な `<text>` ノードと正確な `#HEX` カラー付き）を直接生成できます。PSD や編集可能な PPTX を作成する場合は、NB3 の RGBA レイヤーを上記掲載の `scumble-app/scumble`（PSD）や `BAIKEMARK/happy-figure-edit`（SVG/PPTX）などの OSS と組み合わせて利用します。

### Nano Banana 3 のレイヤー分けにおける解像度と API コストの目安は？

ネイティブ 1K・2K 生成に加え、テキストプロンプトなしの `task: "upscale"` による最大 4K/8K へのアップスケールに対応しています。Google の発表では 1K の価格帯は Nano Banana 2.1 と同一で、コミュニティの API ベンチマークでは 1K 画像 1 枚あたり約 $0.0336、複数リクエストを使う 17 レイヤーの 2K キャラクターのレイヤー分け全体で約 $1 と報告されています。

## Google 公式リファレンス

- [Gemini Nano Banana 3 モデルカード](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — gemini-nano-banana-3 の機能、制限事項、料金体系をまとめた AI Studio 公式モデルカード。
- [Gemini API 画像生成ガイド](https://aistudio.google.com/docs/image-generation) — 透過 RGBA 出力、レイヤー分解、svg_layering、ハードマスク、アップスケーリングを解説する Gemini API 公式ドキュメント。
- [開発者向け Nano Banana 3 ガイド (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Interactions API のパラメータ、レイヤー分解時の thinking_level 設定、マルチターンワークフローを詳述した Google Cloud 開発者ガイド。
- [Nano Banana 究極のプロンプトガイド](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — タイポグラフィ、HEX カラー固定、オブジェクト切り抜き、背景アーティファクト回避のための公式プロンプトベストプラクティス。
- [Nano Banana 3 発表ブログ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — ネイティブレイヤー分解、高密度な視覚認識、8K 対応を発表した Google 公式ブログ記事。
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Nano Banana 3 の画像生成・レイヤー分解機能を活用したエージェンティックワークフローを紹介する Antigravity の発表記事。
- [Google Gemini Cookbook: Nano Banana 入門](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Google Colab ですぐに試せる Nano Banana 画像生成・編集の公式 Jupyter Notebook クイックスタート。
- [Gemini API 画像生成ドキュメント (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — AI Studio の画像生成ドキュメントへリダイレクトされる ai.google.dev の正規エントリポイント。

## クレジット & 削除依頼

掲載されているすべての作品は各クリエイター（`@author`）およびオープンソースのメンテナーに帰属し、すべての項目にクレジットと元リンクを明記しています。作品の更新や削除をご希望のクリエイターの方は、Issue をお立てください。

## ライセンス

[MIT License](./LICENSE) の下で公開されています。
