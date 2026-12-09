# Nano Banana 3 Layering: Generates 4-frame 1024x256 RGBA sprite sheets plus JSON atlases from photos (~$0.0336 per 1K image) (@Densitylucky)

[← Back to README](../README.md) · [简体中文](../README.zh-CN.md) · [日本語](../README.ja.md) · [한국어](../README.ko.md) · [Português (BR)](../README.pt-BR.md) · [Español](../README.es.md) · [Français](../README.fr.md) · [Deutsch](../README.de.md)

![Nano Banana 3 layering showcase: Generates 4-frame 1024x256 RGBA sprite sheets plus JSON atlases from photos (~$0.0336 per 1K image). (@Densitylucky)](../assets/cases/densitylucky-828657.jpg)

## Metadata

- **Author**: `@Densitylucky`
- **Source**: twitter ([Original Post](https://x.com/i/status/2130557809435828657))
- **Category**: Character, Live2D & VTuber Rigging / 角色立绘、Live2D 与 VTuber 拆件
- **Created**: Wed Dec 09 06:59:00 +0000 2026
- **Added**: 2026-12-09
- **Heat / Metrics**: 22.6 percentile · 10 likes · 915 views
- **NB3 Layer Features**: rgba-layers, transparent-png, background-inpaint, hex-font
- **Layer Count**: —

## Summary

Generates 4-frame 1024x256 RGBA sprite sheets plus JSON atlases from photos (~$0.0336 per 1K image).

照片转 1024×256 RGBA 4 帧精灵图与 JSON 图集，1K 单张约 $0.0336。

## Original Post

> 刷了一圈实测突然反应过来，Nano Banana 3 真正的舒适区根本不是画海报，而是做游戏 😂
>
> 像这样随便扔一张照片，搭配 Neon 就能直接批量生成带原生 4 通道透明底的多帧精灵图（Sprite Sheet）+ JSON 图集，横版、等距、俯视角随便切。
>
> 拿它跟隔壁 GPT Image 2.6 对比，做游戏最刚需的几个点刚好全是 Banana 3 的强项：
> - 改细节不乱加戏：GPT 经常自己发挥改氛围，Banana 3 是真指哪改哪，微调动作和局部时角色一致性稳得多；
> - 原生拆图层 + 锁死 Hex 色号：GPT 目前根本没有拆图层功能，Banana 3 能直接把背景、角色、文字拆成独立图层并补全遮挡，还能按 Hex 色号严格统一游戏色板；
> - 透明底更稳 + 批量刷图更便宜：原生 RGBA 透明通道、最高支持 8K，而且单张成本比 GPT Image 2.6 便宜近三成（1K 只要 $0.0336），一口气刷几十帧动作序列完全不肉疼。
>
> 以前独立开发最劝退的就是美术资产、抠图和逐帧对齐，现在感觉一个人真能把 2D 游戏美术管线全包圆了 😭 https://t.co/HJleUzFS91

## Prompt

The creator shared a visual/video demo without posting a verbatim text prompt in the main post. See the original post for details.

Reproduce a similar workflow: [Template 2 (Anime & VTuber Character RGBA Part Splitting)](../data/layering-recipes.md#2-anime--vtuber-character-rgba-part-splitting-live2d-ready). Looking to turn layered character parts into a live VTuber avatar? Try [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

## Related Nano Banana 3 Layering Cases

- [@rickye55 — Splits a character into 17 RGBA layers in 2 API calls (~$1, 3 min) for 2.5D auto-rigging.](./rickye55-047455.md)
- [@iamai_omni — KomaRig open-source tool splits a flat illustration into 10 RGBA parts for 2D Live2D rigging.](./iamai-omni-592842.md)
- [@sonic0828 — Splits an anime illustration into independent parts and builds a 165 FPS Live2D rig in Antigravity.](./sonic0828-856208.md)
