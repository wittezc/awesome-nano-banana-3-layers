# Nano Banana 3 Layering: Generates 14 parts on #FF00FF magenta via API, keyed into an 18-layer Live2D PSD animated in Python (@momotomo1)

[← Back to README](../README.md) · [简体中文](../README.zh-CN.md) · [日本語](../README.ja.md) · [한국어](../README.ko.md) · [Português (BR)](../README.pt-BR.md) · [Español](../README.es.md) · [Français](../README.fr.md) · [Deutsch](../README.de.md)

![Nano Banana 3 layering showcase: Generates 14 parts on #FF00FF magenta via API, keyed into an 18-layer Live2D PSD animated in Python. (@momotomo1)](../assets/cases/momotomo1-584113.jpg)

## Metadata

- **Author**: `@momotomo1`
- **Source**: twitter ([Original Post](https://x.com/i/status/2130579862339584113))
- **Category**: Character, Live2D & VTuber Rigging / 角色立绘、Live2D 与 VTuber 拆件
- **Created**: Wed Dec 09 08:26:38 +0000 2026
- **Added**: 2026-12-09
- **Heat / Metrics**: 79.2 percentile · 260 likes · 15032 views
- **NB3 Layer Features**: background-inpaint, psd-export, live2d-rig
- **Layer Count**: 18レイヤー

## Summary

Generates 14 parts on #FF00FF magenta via API, keyed into an 18-layer Live2D PSD animated in Python.

API 洋红底生成 14 个零件，抠像合成 18 层 Live2D PSD 并用 Python 驱动。

## Original Post

> やばいやばい！！Nano Banana 3でLive2D革命が起きてる！！
>
> うちの子（不可避ちゃん）のキャラクターのイラストから、パーツ分け、アニメーション、音声、BGMまでAIに丸投げして、キャラクターを動かしてみました！！
>
> しかもこれ、Live2D Cubismも動画生成AIも使っていません。
>
> ちなみに今回は、Nano Banana 3のレイヤー分解機能すら使っていません。
>
> 以下、今回の制作手順です👇
>
> 【① キャラクターデザインと基準イラストの生成】
>
> まず、GPT Image 2.6でキャラクターの設定画を2枚生成しました。
>
> 個人的にはGPT Image 2.6の方が絵柄が好みなので、キャラクターデザインにはこちらを使っています。
>
> その後、Google AI StudioのAPIキーと設定画をMuseに渡し、Nano Banana 3を使ったLive2D用の素材制作を依頼します。
>
> Museが画像生成用のPythonスクリプトを作成し、API経由で画像生成を自動化。
>
> まずはパーツ分けの基準となるイラストを生成します。
>
> ・解像度：1752×2336px
> ・正面向き
> ・左右対称
> ・バストアップ
> ・白背景
>
> 【② パーツを個別に生成】
>
> Museがパーツごとのプロンプトを作成し、基準イラストを参照させながらNano Banana 3で個別に画像を生成します。
>
> ・前髪、後ろ髪
> ・顔、耳、首
> ・目、閉じ目
> ・眉、困り眉
> ・口の表情差分
> ・眼鏡、ピアス
> ・服、チーク
>
> 生成時には、以下の条件を指定しています。
>
> ・基準イラストと同じ座標、サイズ
> ・指定したパーツだけを描画
> ・背景はマゼンタ（#FF00FF）一色
> ・他のパーツで隠れている部分も補完
>
> ここがめちゃくちゃ重要です。
>
> 単純に元のイラストを切り抜くのではなく、前髪に隠れている額や耳なども描き直してもらうことで、動かしたときに破綻しにくい素材を作れます。
>
> しかも、個別に14回も画像を生成しているのに、重ね合わせて使えるほどの一貫性を維持できているんです。
>
> 【③ 透過処理とPSDファイルの生成】
>
> Museが生成した画像をプログラムで処理します。
>
> ・マゼンタ背景を透過
> ・半透明部分に残った背景色を除去
> ・パーツごとに輪郭を調整
> ・目や眉を左右別々のレイヤーに分割
> ・正しい重ね順でPSDファイルに格納
> ・重ね合わせた画像を検証
>
> 最終的に18レイヤー、約15MBのLive2D用PSDファイルが完成しました。
>
> ここまでの素材制作はすべてMuseとNano Banana 3に丸投げです。手作業でのパーツ分けはしていません。
>
> 【④ Claude Codeでキャラクターを動かす】
>
> 完成したPSDファイルをClaude Codeに渡し、声付きの自己紹介動画を作ってもらいます。
>
> ちなみに、全工程をMuseかClaude Codeのどちらか一方に任せてもいいと思います。
>
> 個人的にMuseはAPIキーの管理が楽で、Claude Codeは動画制作や編集に強いと感じているので、今回は使い分けています。
>
> キャラクターの動きはPythonとOpenCVで実装しています。
>
> ・瞬き：目の変形と表情差分の切り替え
> ・口パク：音声の音量に合わせて口を変形
> ・呼吸：身体をわずかに伸縮
> ・首かしげ：首を支点に頭部を回転
> ・立体感：パーツごとに異なる奥行きを設定
> ・髪の揺れ：ばねの物理演算
> ・ピアスの揺れ：振り子の物理演算
> ・表情：眉、目、口、チークの切り替え
>
> 首を傾けたときに胸元まで動いてしまわないように、首の付け根に向かって変形量を徐々に減らす処理まで実装していました。
>
> 【⑤ 音声・BGM・効果音の制作】
>
> ・Claude Codeが自己紹介の台本を作成
> ・Style-Bert-VITS2で音声合成
> ・セリフごとに声のスタイルを変更
> ・Whisperで文字起こしして読み上げを確認
> ・BGMと効果音を数式から合成
> ・セリフ中は自動でBGMの音量を下げる
> ・セリフに合わせて表情やカメラ演出を調整
>
> なんと、BGMすら音楽生成AIを使わず、プログラムで作っています。
>
> 【⑥ 動画のレンダリング】
>
> Claude Codeが描画結果をコマ送りで確認し、演出やパーツの位置を修正。
>
> 最終的にFFmpegで動画として書き出しました。
>
> ・1080×1920px
> ・30fps
> ・17.4秒
> ・全522フレーム
> ・レンダリング時間：約1分40秒
>
> 動画生成AIとは異なり、セリフや表情、動き、カメラ演出などを後から個別に修正できるのも大きなメリットです。
>
> 【まとめ】
>
> 普段GPT Image 2.6も使っていますが、参照画像の座標や形状を維持しながら特定のパーツだけを描き出す能力は、体感ではNano Banana 3の方がはるかに高い気がします。
>
> 他の画像生成AIで作ったイラストでも、ここまで綺麗にパーツ分けできるという点にも注目です。
>
> 好きな画像生成AIでキャラクターを作り、Nano Banana 3でパーツ分けし、コーディングAIで動かす。
>
> 今回は自己紹介動画ですが、VTuberやゲーム、リアルタイムで動くAIキャラクターなどにも応用できそうですよね。
>
> これ、個人でのキャラクター制作のハードルが一気に下がるのでは……！？
>
> 動画作るのも大好きなのでもっと色々チャレンジできるようになりそうで嬉しすぎるぜぇぇ！！！

## Prompt

The creator shared a visual/video demo without posting a verbatim text prompt in the main post. See the original post for details.

Reproduce a similar workflow: [Template 2 (Anime & VTuber Character RGBA Part Splitting)](../data/layering-recipes.md#2-anime--vtuber-character-rgba-part-splitting-live2d-ready). Looking to turn layered character parts into a live VTuber avatar? Try [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

## Related Nano Banana 3 Layering Cases

- [@rickye55 — Splits a character into 17 RGBA layers in 2 API calls (~$1, 3 min) for 2.5D auto-rigging.](./rickye55-047455.md)
- [@iamai_omni — KomaRig open-source tool splits a flat illustration into 10 RGBA parts for 2D Live2D rigging.](./iamai-omni-592842.md)
- [@sonic0828 — Splits an anime illustration into independent parts and builds a 165 FPS Live2D rig in Antigravity.](./sonic0828-856208.md)
