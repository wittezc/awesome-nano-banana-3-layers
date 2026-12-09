#!/usr/bin/env python3
"""Static repository builder for awesome-nano-banana-3-layers."""

from __future__ import annotations

import argparse
import difflib
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

CATEGORIES: list[dict[str, str]] = [
    {
        "key": "character",
        "en": "Character, Live2D & VTuber Rigging",
        "zh": "角色立绘、Live2D 与 VTuber 拆件",
    },
    {
        "key": "design",
        "en": "Poster, E-commerce & Design Layers",
        "zh": "海报与电商设计拆层",
    },
    {
        "key": "diagram",
        "en": "Diagrams, Scientific Figures & Editable SVG/PPT",
        "zh": "科研图、架构图与可编辑 SVG/PPT",
    },
    {
        "key": "scene3d",
        "en": "2.5D, 3D Scenes & Game Environments",
        "zh": "2.5D / 3D 场景与游戏分层",
    },
    {
        "key": "workflow",
        "en": "Layering Techniques, Demos & Workflows",
        "zh": "拆图层实测、多轮编辑与工作流",
    },
]

CATEGORY_MAP = {c["key"]: c for c in CATEGORIES}

LANGUAGES: list[dict[str, str]] = [
    {
        "code": "en",
        "label": "English",
        "readme": "README.md",
        "recipes": "data/layering-recipes.md",
    },
    {
        "code": "zh-CN",
        "label": "简体中文",
        "readme": "README.zh-CN.md",
        "recipes": "data/layering-recipes.zh-CN.md",
    },
    {
        "code": "ja",
        "label": "日本語",
        "readme": "README.ja.md",
        "recipes": "data/layering-recipes.ja.md",
    },
    {
        "code": "ko",
        "label": "한국어",
        "readme": "README.ko.md",
        "recipes": "data/layering-recipes.ko.md",
    },
    {
        "code": "pt-BR",
        "label": "Português (BR)",
        "readme": "README.pt-BR.md",
        "recipes": "data/layering-recipes.pt-BR.md",
    },
    {
        "code": "es",
        "label": "Español",
        "readme": "README.es.md",
        "recipes": "data/layering-recipes.es.md",
    },
    {
        "code": "fr",
        "label": "Français",
        "readme": "README.fr.md",
        "recipes": "data/layering-recipes.fr.md",
    },
    {
        "code": "de",
        "label": "Deutsch",
        "readme": "README.de.md",
        "recipes": "data/layering-recipes.de.md",
    },
]

MAKEVTUBER_MODEL_URL = (
    "https://makevtuber.com/ai-vtuber-model"
    "?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers"
)
MAKEVTUBER_PNGTUBER_URL = (
    "https://makevtuber.com/pngtuber"
    "?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers"
)

NO_VERBATIM_PROMPT_MSG = (
    "The creator shared a visual/video demo without posting a verbatim text prompt "
    "in the main post. See the original post for details."
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build awesome-nano-banana-3-layers GitHub repository pages."
    )
    parser.add_argument("--site-json", required=True, help="Path to cleaned site.json")
    parser.add_argument(
        "--media-dir", required=True, help="Path to media directory with manifest.json"
    )
    parser.add_argument("--date", required=True, help="Build date (YYYY-MM-DD)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify generated text files match disk without writing anything",
    )
    return parser.parse_args()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def format_likes_badge(likes: int) -> str:
    if likes >= 1000:
        return f"{likes / 1000:.1f}K"
    return str(likes)


def resolve_local_poster(raw_path: str | None, media_dir: Path) -> Path | None:
    if not raw_path or not isinstance(raw_path, str):
        return None
    candidate = Path(raw_path)
    if candidate.is_file():
        return candidate
    rel_candidate = media_dir / raw_path
    if rel_candidate.is_file():
        return rel_candidate
    return None


def normalize_prompt(prompt: str) -> str:
    return re.sub(r"\s+", " ", prompt.strip()).lower()


def is_valid_http_url(url: Any) -> bool:
    return isinstance(url, str) and (
        url.startswith("https://") or url.startswith("http://")
    )


def has_substantive_content(case: dict[str, Any], has_local_img: bool) -> bool:
    if has_local_img:
        return True
    media = case.get("media") or {}
    if is_valid_http_url(media.get("poster")) or bool(media.get("urls")):
        return True
    extract = case.get("extract") or {}
    for field in (
        case.get("text"),
        extract.get("prompt"),
        extract.get("relevance_reason"),
    ):
        if isinstance(field, str) and field.strip():
            return True
    return False


def load_existing_added_dates(cases_json_path: Path) -> tuple[dict[str, str], dict[str, str]]:
    by_id: dict[str, str] = {}
    by_url: dict[str, str] = {}
    if not cases_json_path.is_file():
        return by_id, by_url
    try:
        data = load_json(cases_json_path)
    except Exception:
        return by_id, by_url
    for item in data.get("cases", []):
        added = item.get("added")
        if not isinstance(added, str) or not added.strip():
            continue
        cid = item.get("id")
        surl = item.get("source_url")
        if isinstance(cid, str) and cid:
            by_id[cid] = added
        if isinstance(surl, str) and surl:
            by_url[surl] = added
    return by_id, by_url


def sanitize_slug(raw_slug: str, used_slugs: set[str], case_id: str) -> str:
    base = re.sub(r"[^a-zA-Z0-9._-]+", "-", raw_slug.strip()).strip("-")
    if not base:
        base = re.sub(r"[^a-zA-Z0-9._-]+", "-", case_id.strip()).strip("-") or "case"
    slug = base
    if slug in used_slugs:
        suffix = re.sub(r"[^a-zA-Z0-9]+", "", case_id)[:6] or "dup"
        slug = f"{base}-{suffix}"
        idx = 2
        while slug in used_slugs:
            slug = f"{base}-{suffix}-{idx}"
            idx += 1
    used_slugs.add(slug)
    return slug


def prepare_cases(
    site_data: dict[str, Any],
    manifest_map: dict[str, dict[str, Any]],
    media_dir: Path,
    existing_by_id: dict[str, str],
    existing_by_url: dict[str, str],
    build_date: str,
    summaries_map: dict[str, dict[str, str]] | None = None,
) -> list[dict[str, Any]]:
    raw_cases = site_data.get("cases", [])
    core_cases = [
        c
        for c in raw_cases
        if isinstance(c, dict) and (c.get("extract") or {}).get("relevance") == "core"
    ]

    def sort_key(c: dict[str, Any]) -> tuple[float, int, str]:
        heat = c.get("heat_percentile")
        heat_val = float(heat) if isinstance(heat, (int, float)) else 0.0
        metrics = c.get("metrics") or {}
        likes = metrics.get("likes")
        likes_val = int(likes) if isinstance(likes, (int, float)) else 0
        return (-heat_val, -likes_val, str(c.get("id") or ""))

    core_cases.sort(key=sort_key)

    seen_prompts: set[str] = set()
    seen_urls: set[str] = set()
    used_slugs: set[str] = set()
    prepared: list[dict[str, Any]] = []

    for case in core_cases:
        cid = str(case.get("id") or "")
        m_entry = manifest_map.get(cid, {})
        local_poster = resolve_local_poster(m_entry.get("local_poster"), media_dir)

        if not has_substantive_content(case, local_poster is not None):
            continue

        extract = case.get("extract") or {}
        raw_prompt = extract.get("prompt")
        prompt_str = raw_prompt.strip() if isinstance(raw_prompt, str) else ""
        source_url = str(case.get("source_url") or "").strip()

        if prompt_str:
            norm_p = normalize_prompt(prompt_str)
            if norm_p in seen_prompts:
                continue
            seen_prompts.add(norm_p)
        elif source_url:
            if source_url in seen_urls:
                continue
            seen_urls.add(source_url)

        slug = sanitize_slug(str(case.get("slug") or cid), used_slugs, cid)
        category = str(extract.get("category") or "workflow")
        if category not in CATEGORY_MAP:
            category = "workflow"

        media = case.get("media") or {}
        remote_poster = media.get("poster") if is_valid_http_url(media.get("poster")) else None
        if local_poster is not None:
            public_image: str | None = f"assets/cases/{slug}.jpg"
        elif remote_poster:
            public_image = remote_poster
        else:
            public_image = None

        recipe = extract.get("recipe") or {}
        layer_features = [
            str(x) for x in (recipe.get("layer_features") or []) if str(x).strip()
        ]
        raw_layer_count = recipe.get("layer_count")
        if isinstance(raw_layer_count, list):
            layer_count = [str(x) for x in raw_layer_count if str(x).strip()]
        elif raw_layer_count is not None and str(raw_layer_count).strip():
            layer_count = [str(raw_layer_count).strip()]
        else:
            layer_count = []

        metrics = case.get("metrics") or {}
        likes = int(metrics.get("likes") or 0)
        views = int(metrics.get("views") or 0)
        heat = case.get("heat_percentile")
        heat_val = float(heat) if isinstance(heat, (int, float)) else 0.0
        has_video = bool(media.get("has_video"))

        slug_summary = (summaries_map or {}).get(slug) or {}
        summary_en = str(slug_summary.get("en") or "").strip()
        summary_zh = str(slug_summary.get("zh") or "").strip()

        added = existing_by_id.get(cid) or existing_by_url.get(source_url) or build_date

        prepared.append(
            {
                "id": cid,
                "slug": slug,
                "source": str(case.get("source") or ""),
                "source_url": source_url,
                "author": str(case.get("author") or "unknown").lstrip("@"),
                "text": str(case.get("text") or ""),
                "created_at": str(case.get("created_at") or ""),
                "added": added,
                "heat_percentile": heat_val,
                "metrics": {"likes": likes, "views": views},
                "has_video": has_video,
                "category": category,
                "case_type": str(extract.get("case_type") or ""),
                "relevance_reason": str(extract.get("relevance_reason") or "").strip(),
                "summary_en": summary_en,
                "summary_zh": summary_zh,
                "prompt": prompt_str,
                "prompt_partial": bool(extract.get("prompt_partial")),
                "recipe": {
                    "layer_features": layer_features,
                    "layer_count": layer_count,
                },
                "image": public_image,
                "_local_poster_path": local_poster,
            }
        )

    return prepared


def truncate_one_line(text: str, max_len: int = 110) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    if len(clean) <= max_len:
        return clean
    return clean[: max_len - 1].rstrip() + "…"


def format_recipe_meta(case: dict[str, Any], is_zh: bool = False) -> str:
    parts: list[str] = []
    lc = case["recipe"]["layer_count"]
    if lc:
        lc_str = "/".join(lc)
        if not is_zh:
            lc_str = re.sub(r"\s*(层|レイヤー)", " layers", lc_str)
        if re.search(r"(layer|层|レイヤー|part)", lc_str, re.I):
            parts.append(lc_str)
        else:
            parts.append(f"{lc_str} layers")
    lf = case["recipe"]["layer_features"]
    if lf:
        parts.append(", ".join(lf[:3]))
    if case["prompt"]:
        parts.append("Verbatim Prompt")
    if not parts:
        return "Core Case"
    return " · ".join(parts)


def readme_image_src(case: dict[str, Any]) -> str | None:
    img = case.get("image")
    if not img:
        return None
    if is_valid_http_url(img):
        return img
    return f"./{img}"


def case_page_image_src(case: dict[str, Any]) -> str | None:
    img = case.get("image")
    if not img:
        return None
    if is_valid_http_url(img):
        return img
    return f"../{img}"


def slugify_heading(text: str) -> str:
    anchor = text.lower()
    anchor = re.sub(r"[^\w\s-]", "", anchor)
    anchor = re.sub(r"\s", "-", anchor.strip())
    return anchor


def parse_recipes(recipes_md_path: Path) -> list[dict[str, str]]:
    if not recipes_md_path.is_file():
        return []
    content = recipes_md_path.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^## ", content)
    recipes: list[dict[str, str]] = []
    for sec in sections[1:]:
        sec_lines = sec.splitlines()
        title = sec_lines[0].strip() if sec_lines else ""
        if not title:
            continue
        body = "\n".join(sec_lines[1:])
        m = re.search(r"```text\s*\n(.*?)\n```", body, re.DOTALL)
        prompt_text = m.group(1).strip() if m else ""
        recipes.append(
            {
                "title": title,
                "anchor": slugify_heading(title),
                "prompt": prompt_text,
            }
        )
    return recipes


def render_lang_bar(current_code: str) -> str:
    parts: list[str] = []
    for entry in LANGUAGES:
        if entry["code"] == current_code:
            parts.append(f"**{entry['label']}**")
        else:
            parts.append(f"[{entry['label']}](./{entry['readme']})")
    return " · ".join(parts)


def render_gallery_table(
    cases: list[dict[str, Any]],
    lang: str = "en",
    i18n: dict[str, Any] | None = None,
) -> str:
    is_zh = lang in ("zh", "zh-CN")
    ui = (i18n or {}).get("ui") or {}
    i18n_summaries = (i18n or {}).get("summaries") or {}
    post_label = html.escape(str(ui.get("card_post") or "Post"), quote=True)
    raw_details = str(ui.get("card_details") or "Details")
    if lang != "en" and "(EN)" not in raw_details:
        raw_details = f"{raw_details} (EN)"
    details_label = html.escape(raw_details, quote=True)

    lines: list[str] = ["<table>"]
    for idx in range(0, len(cases), 3):
        row = cases[idx : idx + 3]
        lines.append("  <tr>")
        for case in row:
            slug = case["slug"]
            author = html.escape(case["author"], quote=True)
            source_url = html.escape(case["source_url"], quote=True)
            if i18n is not None:
                raw_desc = (
                    i18n_summaries.get(slug)
                    or case.get("summary_en")
                    or case["relevance_reason"]
                )
            elif is_zh:
                raw_desc = (
                    case.get("summary_zh")
                    or case.get("summary_en")
                    or case["relevance_reason"]
                )
            else:
                raw_desc = case.get("summary_en") or case["relevance_reason"]
            summary = html.escape(truncate_one_line(raw_desc, 110), quote=True)
            meta = html.escape(format_recipe_meta(case, is_zh=is_zh), quote=True)
            img_src = readme_image_src(case)
            media_icon = "🎬" if case.get("has_video") else "🖼️"
            likes = int((case.get("metrics") or {}).get("likes") or 0)
            likes_part = f" · ❤️ {format_likes_badge(likes)}" if likes >= 50 else ""

            cell_parts = ['    <td width="33%" valign="top">']
            if img_src:
                esc_img = html.escape(img_src, quote=True)
                alt_prefix = "Nano Banana 3 layer decomposition: "
                alt_suffix = f" (@{case['author']})"
                max_desc_budget = max(16, 140 - len(alt_prefix) - len(alt_suffix))
                alt_desc = truncate_one_line(raw_desc, max_desc_budget)
                alt_raw = f"{alt_prefix}{alt_desc}{alt_suffix}"
                esc_alt = html.escape(alt_raw, quote=True)
                while len(esc_alt) > 140 and max_desc_budget > 12:
                    max_desc_budget -= 8
                    alt_desc = truncate_one_line(raw_desc, max_desc_budget)
                    alt_raw = f"{alt_prefix}{alt_desc}{alt_suffix}"
                    esc_alt = html.escape(alt_raw, quote=True)
                cell_parts.append(
                    f'      <a href="./cases/{slug}.md"><img src="{esc_img}" '
                    f'alt="{esc_alt}" width="100%" /></a><br />'
                )
            cell_parts.append(
                f'      <strong>@{author}</strong> · {media_icon}{likes_part} '
                f'· <a href="{source_url}">{post_label}</a> '
                f'· <a href="./cases/{slug}.md">{details_label}</a><br />'
            )
            if summary:
                cell_parts.append(f"      {summary}<br />")
            cell_parts.append(f"      <sub>{meta}</sub>")
            cell_parts.append("    </td>")
            lines.extend(cell_parts)

        for _ in range(3 - len(row)):
            lines.append('    <td width="33%"></td>')
        lines.append("  </tr>")
    lines.append("</table>")
    return "\n".join(lines)


def render_readme(
    lang: str,
    cases: list[dict[str, Any]],
    ecosystem: dict[str, Any],
    recipes: list[dict[str, str]],
    build_date: str,
    has_mosaic: bool,
    i18n: dict[str, Any] | None = None,
    recipes_rel: str | None = None,
    faq_entry: dict[str, Any] | None = None,
) -> str:
    tools = sorted(
        ecosystem.get("tools", []),
        key=lambda t: (-int(t.get("stars") or 0), str(t.get("full_name") or "")),
    )
    official_refs = ecosystem.get("official_refs", [])

    grouped: dict[str, list[dict[str, Any]]] = {c["key"]: [] for c in CATEGORIES}
    for case in cases:
        grouped[case["category"]].append(case)
    active_categories = [c for c in CATEGORIES if grouped[c["key"]]]

    lang_code = "zh-CN" if lang in ("zh", "zh-CN") else lang
    is_zh = lang_code == "zh-CN"
    lines: list[str] = []

    lines.append(render_lang_bar(lang_code))
    lines.append("")
    h1_title = (faq_entry or {}).get("h1_title") or "Awesome Nano Banana 3 Layers"
    lines.append(f"# {h1_title}")
    lines.append("")

    if has_mosaic:
        lines.append('<p align="center">')
        lines.append(
            '  <img src="./assets/_readme/mosaic.jpg" '
            'alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, '
            'RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="800" />'
        )
        lines.append("</p>")
        lines.append("")

    if i18n is not None:
        ui = i18n["ui"]
        tools_i18n = i18n.get("tools") or {}
        refs_i18n = i18n.get("official_refs") or {}
        cat_titles = ui["categories"]

        sec_tools = ui["sec_tools"]
        sec_recipes = ui["sec_recipes"]
        sec_refs = ui["sec_refs"]

        subtitle = (faq_entry or {}).get("seo_subtitle") or ui["tagline"]
        lines.append(subtitle)
        lines.append("")

        # Badges
        lines.append(
            f"![Unique Cases](https://img.shields.io/badge/Unique%20Cases-{len(cases)}-blue) "
            f"![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-{len(tools)}-green) "
            f"![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-{len(recipes)}-purple) "
            f"![Official Guides](https://img.shields.io/badge/Official%20Guides-{len(official_refs)}-orange) "
            f"![Updated](https://img.shields.io/badge/Updated-{build_date.replace('-', '--')}-lightgrey)"
        )
        lines.append("")

        # Quick Jump navigation bar
        jump_links: list[str] = [
            f"[{ui['nav_tools']}](#{slugify_heading(sec_tools)})",
            f"[{ui['nav_recipes']}](#{slugify_heading(sec_recipes)})",
        ]
        for cat in active_categories:
            title = cat_titles[cat["key"]]
            anchor = slugify_heading(title)
            count = len(grouped[cat["key"]])
            jump_links.append(f"[{title} ({count})](#{anchor})")
        if faq_entry and faq_entry.get("sec_faq") and faq_entry.get("nav_faq"):
            jump_links.append(
                f"[{faq_entry['nav_faq']}](#{slugify_heading(faq_entry['sec_faq'])})"
            )
        jump_links.append(f"[{ui['nav_docs']}](#{slugify_heading(sec_refs)})")
        lines.append(f"**{ui['quick_jump_label']}** {' · '.join(jump_links)}")
        lines.append("")

        # MakeVTuber banner
        lines.append(f"> {ui['promo_top']}")
        lines.append("")

        # Open-source tools table
        lines.append(f"## {sec_tools}")
        lines.append("")
        lines.append(
            f"| {ui['th_project']} | {ui['th_category']} | {ui['th_stars']} | "
            f"{ui['th_demo']} | {ui['th_desc']} |"
        )
        lines.append("| --- | --- | ---: | --- | --- |")

        demo_text = ui.get("demo_link_text") or "Demo"
        for tool in tools:
            full_name = tool.get("full_name", "")
            url = tool.get("url", "")
            cat_name = tool.get("category", "")
            stars = int(tool.get("stars") or 0)
            demo_url = tool.get("live_demo_url")
            demo_cell = f"[{demo_text}]({demo_url})" if demo_url else "—"
            desc = tools_i18n.get(full_name) or tool.get("one_liner_en") or ""
            lines.append(
                f"| [{full_name}]({url}) | `{cat_name}` | {stars} | {demo_cell} | {desc} |"
            )
        lines.append("")

        # Copy-ready recipes
        recipes_path_rel = recipes_rel or f"data/layering-recipes.{lang_code}.md"
        recipes_file = f"./{recipes_path_rel}"
        lines.append(f"## {sec_recipes}")
        lines.append("")
        lines.append(ui["recipes_intro"])
        lines.append("")

        for recipe in recipes:
            r_title = html.escape(recipe["title"], quote=True)
            r_prompt = recipe["prompt"]
            fence = "````" if "```" in r_prompt else "```"
            lines.append("<details>")
            lines.append(f"<summary><strong>{r_title}</strong></summary>")
            lines.append("")
            lines.append(f"{fence}text")
            lines.append(r_prompt)
            lines.append(fence)
            lines.append("")
            lines.append("</details>")
            lines.append("")

        lines.append(f"{ui['recipes_more']} [{recipes_path_rel}]({recipes_file})")
        lines.append("")

        # Category galleries
        for cat in active_categories:
            title = cat_titles[cat["key"]]
            cat_cases = grouped[cat["key"]]
            lines.append(f"## {title}")
            lines.append("")
            if cat["key"] == "character":
                lines.append(f"> {ui['promo_character']}")
                lines.append("")
            lines.append(render_gallery_table(cat_cases, lang=lang_code, i18n=i18n))
            lines.append("")

        # FAQ
        if faq_entry and faq_entry.get("sec_faq"):
            lines.append(f"## {faq_entry['sec_faq']}")
            lines.append("")
            for item in faq_entry.get("items", []):
                lines.append(f"### {item['q']}")
                lines.append("")
                lines.append(item["a"])
                lines.append("")

        # Official refs
        lines.append(f"## {sec_refs}")
        lines.append("")
        for ref in official_refs:
            ref_url = ref.get("url", "")
            ref_entry = refs_i18n.get(ref_url) or {}
            ref_title = ref_entry.get("title") or ref.get("title", "")
            ref_summary = ref_entry.get("summary") or ref.get("summary_en", "")
            lines.append(f"- [{ref_title}]({ref_url}) — {ref_summary}")
        lines.append("")

        # Credits & License
        lines.append(f"## {ui['sec_credits']}")
        lines.append("")
        lines.append(ui["credits_body"])
        lines.append("")
        lines.append(f"## {ui['sec_license']}")
        lines.append("")
        lines.append(ui["license_body"])
        lines.append("")

        return "\n".join(lines)

    if faq_entry and faq_entry.get("seo_subtitle"):
        lines.append(faq_entry["seo_subtitle"])
    elif is_zh:
        lines.append(
            "精选 **Google Nano Banana 3** 原生分层（RGBA 透明通道、Z-order 拆件、"
            "SVG 分层、深度/法线图与 2.5D/3D 场景）高热度实战案例、开源工具与可复制 Prompt 模板。"
        )
    else:
        lines.append(
            "A curated collection of high-signal **Google Nano Banana 3** native layering "
            "showcases (RGBA decomposition, Live2D rigging, editable SVG/PPT, depth/normal "
            "maps, and 2.5D/3D scenes), open-source tools, and copy-ready prompt recipes."
        )
    lines.append("")

    # Badges
    lines.append(
        f"![Unique Cases](https://img.shields.io/badge/Unique%20Cases-{len(cases)}-blue) "
        f"![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-{len(tools)}-green) "
        f"![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-{len(recipes)}-purple) "
        f"![Official Guides](https://img.shields.io/badge/Official%20Guides-{len(official_refs)}-orange) "
        f"![Updated](https://img.shields.io/badge/Updated-{build_date.replace('-', '--')}-lightgrey)"
    )
    lines.append("")

    sec_tools_heading = "开源分层工具与在线演示" if is_zh else "Open-Source Layering Tools & Live Demos"
    sec_recipes_heading = "可复制实战分层 Prompt 模板" if is_zh else "Copy-Ready Layering Prompt Recipes"
    sec_refs_heading = "Google 官方参考文档" if is_zh else "Official Google References"

    # Quick Jump navigation bar
    jump_links_en_zh: list[str] = []
    if is_zh:
        jump_links_en_zh.append(f"[开源工具与演示](#{slugify_heading(sec_tools_heading)})")
        jump_links_en_zh.append(f"[Prompt 模板](#{slugify_heading(sec_recipes_heading)})")
    else:
        jump_links_en_zh.append(f"[Tools & Demos](#{slugify_heading(sec_tools_heading)})")
        jump_links_en_zh.append(f"[Prompt Recipes](#{slugify_heading(sec_recipes_heading)})")
    for cat in active_categories:
        title = cat["zh"] if is_zh else cat["en"]
        anchor = slugify_heading(title)
        count = len(grouped[cat["key"]])
        jump_links_en_zh.append(f"[{title} ({count})](#{anchor})")
    if faq_entry and faq_entry.get("sec_faq") and faq_entry.get("nav_faq"):
        jump_links_en_zh.append(
            f"[{faq_entry['nav_faq']}](#{slugify_heading(faq_entry['sec_faq'])})"
        )
    if is_zh:
        jump_links_en_zh.append(f"[Google 官方文档](#{slugify_heading(sec_refs_heading)})")
    else:
        jump_links_en_zh.append(f"[Official Docs](#{slugify_heading(sec_refs_heading)})")
    lines.append(f"**Quick Jump:** {' · '.join(jump_links_en_zh)}")
    lines.append("")

    # Concise MakeVTuber banner
    if is_zh:
        lines.append(
            f"> 想把拆好的二次元分层立绘直接变成可动的 VTuber 或 PNGTuber 形象？"
            f"试试 [MakeVTuber]({MAKEVTUBER_MODEL_URL})（或 [PNGTuber Maker]({MAKEVTUBER_PNGTUBER_URL})）。"
        )
    else:
        lines.append(
            f"> Looking to turn layered anime art straight into a working VTuber or PNGTuber avatar? "
            f"Try [MakeVTuber]({MAKEVTUBER_MODEL_URL}) (or [PNGTuber Maker]({MAKEVTUBER_PNGTUBER_URL}))."
        )
    lines.append("")

    # Open-source tools table (first actionable section)
    if is_zh:
        lines.append(f"## {sec_tools_heading}")
        lines.append("")
        lines.append("| 项目 | 分类 | Stars | 在线演示 | 简介 |")
        lines.append("| --- | --- | ---: | --- | --- |")
    else:
        lines.append(f"## {sec_tools_heading}")
        lines.append("")
        lines.append("| Project | Category | Stars | Live Demo | What it does |")
        lines.append("| --- | --- | ---: | --- | --- |")

    for tool in tools:
        full_name = tool.get("full_name", "")
        url = tool.get("url", "")
        cat_name = tool.get("category", "")
        stars = int(tool.get("stars") or 0)
        demo_url = tool.get("live_demo_url")
        demo_cell = f"[Demo]({demo_url})" if demo_url else "—"
        desc = (
            tool.get("one_liner_zh") or tool.get("one_liner_en") or ""
            if is_zh
            else tool.get("one_liner_en") or ""
        )
        lines.append(
            f"| [{full_name}]({url}) | `{cat_name}` | {stars} | {demo_cell} | {desc} |"
        )
    lines.append("")

    # Copy-ready recipes (expandable inline prompt blocks)
    recipes_file = "./data/layering-recipes.zh-CN.md" if is_zh else "./data/layering-recipes.md"
    if is_zh:
        lines.append(f"## {sec_recipes_heading}")
        lines.append("")
        lines.append("点击展开任意模板即可直接复制 Prompt：")
    else:
        lines.append(f"## {sec_recipes_heading}")
        lines.append("")
        lines.append("Expand any template below to copy the ready-to-use prompt:")
    lines.append("")

    for recipe in recipes:
        r_title = html.escape(recipe["title"], quote=True)
        r_prompt = recipe["prompt"]
        fence = "````" if "```" in r_prompt else "```"
        lines.append("<details>")
        lines.append(f"<summary><strong>{r_title}</strong></summary>")
        lines.append("")
        lines.append(f"{fence}text")
        lines.append(r_prompt)
        lines.append(fence)
        lines.append("")
        lines.append("</details>")
        lines.append("")

    if is_zh:
        lines.append(
            f"完整 API 参数与避坑指南见：[data/layering-recipes.zh-CN.md]({recipes_file})"
        )
    else:
        lines.append(
            f"Full API parameters and pitfalls: [data/layering-recipes.md]({recipes_file})"
        )
    lines.append("")

    # Category galleries
    for cat in active_categories:
        title = cat["zh"] if is_zh else cat["en"]
        cat_cases = grouped[cat["key"]]
        lines.append(f"## {title}")
        lines.append("")
        if cat["key"] == "character":
            if is_zh:
                lines.append(
                    f"> 将拆好的角色部件直接驱动起来：体验 [MakeVTuber]({MAKEVTUBER_MODEL_URL}) "
                    f"或 [PNGTuber Maker]({MAKEVTUBER_PNGTUBER_URL})。"
                )
            else:
                lines.append(
                    f"> Turn extracted character parts into a live avatar: try "
                    f"[MakeVTuber]({MAKEVTUBER_MODEL_URL}) or "
                    f"[PNGTuber Maker]({MAKEVTUBER_PNGTUBER_URL})."
                )
            lines.append("")
        lines.append(render_gallery_table(cat_cases, lang=lang_code))
        lines.append("")

    # FAQ
    if faq_entry and faq_entry.get("sec_faq"):
        lines.append(f"## {faq_entry['sec_faq']}")
        lines.append("")
        for item in faq_entry.get("items", []):
            lines.append(f"### {item['q']}")
            lines.append("")
            lines.append(item["a"])
            lines.append("")

    # Official refs
    lines.append(f"## {sec_refs_heading}")
    lines.append("")
    for ref in official_refs:
        lines.append(
            f"- [{ref.get('title', '')}]({ref.get('url', '')}) — {ref.get('summary_en', '')}"
        )
    lines.append("")

    # Credits & Takedown
    if is_zh:
        lines.append("## 致谢与下架说明")
        lines.append("")
        lines.append(
            "本仓库收录的所有案例与演示均归原作者（`@author`）及对应开源项目维护者所有，"
            "每条条目均附原始出处链接。如您是原作者并希望修改署名或移除相关素材，请提交 Issue 或联系维护者处理。"
        )
        lines.append("")
        lines.append("## 开源协议")
        lines.append("")
        lines.append("本仓库整理内容与构建脚本采用 [MIT License](./LICENSE) 开源。")
    else:
        lines.append("## Credits & Takedown")
        lines.append("")
        lines.append(
            "All showcased works belong to their respective creators (`@author`) and "
            "open-source maintainers, with direct attribution and source links on every entry. "
            "If you are a creator and would like your work updated or removed, please open an issue."
        )
        lines.append("")
        lines.append("## License")
        lines.append("")
        lines.append("Released under the [MIT License](./LICENSE).")
    lines.append("")

    return "\n".join(lines)


def reproduce_workflow_line(category: str, recipes_en: list[dict[str, str]]) -> str:
    a1 = (
        recipes_en[0]["anchor"]
        if len(recipes_en) > 0
        else "1-poster--e-commerce-4-layer-decomposition-z-order--background-inpainting"
    )
    a2 = (
        recipes_en[1]["anchor"]
        if len(recipes_en) > 1
        else "2-anime--vtuber-character-rgba-part-splitting-live2d-ready"
    )
    a3 = (
        recipes_en[2]["anchor"]
        if len(recipes_en) > 2
        else "3-layered-editable-svg-with-live-text--hex-lock"
    )
    a4 = (
        recipes_en[3]["anchor"]
        if len(recipes_en) > 3
        else "4-clean-transparent-png-cutout--2d-game-sprite"
    )
    if category == "character":
        return (
            "Reproduce a similar workflow: "
            f"[Template 2 (Anime & VTuber Character RGBA Part Splitting)](../data/layering-recipes.md#{a2}). "
            "Looking to turn layered character parts into a live VTuber avatar? "
            f"Try [MakeVTuber]({MAKEVTUBER_MODEL_URL})."
        )
    if category == "design":
        return (
            "Reproduce a similar workflow: "
            f"[Template 1 (Poster & E-commerce 4-Layer Decomposition)](../data/layering-recipes.md#{a1})."
        )
    if category == "diagram":
        return (
            "Reproduce a similar workflow: "
            f"[Template 3 (Layered Editable SVG)](../data/layering-recipes.md#{a3})."
        )
    return (
        "Reproduce a similar workflow: "
        f"[Template 1 (Poster & E-commerce 4-Layer Decomposition)](../data/layering-recipes.md#{a1}) "
        f"& [Template 4 (Clean Transparent PNG Cutout & 2D Game Sprite)](../data/layering-recipes.md#{a4})."
    )


def render_case_page(
    case: dict[str, Any],
    recipes_en: list[dict[str, str]] | None = None,
    all_cases: list[dict[str, Any]] | None = None,
) -> str:
    cat_info = CATEGORY_MAP[case["category"]]
    raw_title_en = re.sub(
        r"\s+",
        " ",
        (case.get("summary_en") or case["relevance_reason"] or cat_info["en"]),
    ).strip().rstrip(".")
    short_title = truncate_one_line(raw_title_en, 120).rstrip(".")
    lang_backlinks = " · ".join(
        f"[{entry['label']}](../{entry['readme']})"
        for entry in LANGUAGES
        if entry["code"] != "en"
    )
    lines: list[str] = [
        f"# Nano Banana 3 Layering: {short_title} (@{case['author']})",
        "",
        f"[← Back to README](../README.md) · {lang_backlinks}",
        "",
    ]

    img_src = case_page_image_src(case)
    if img_src:
        summary_alt = re.sub(
            r"\s+",
            " ",
            (case.get("summary_en") or case["relevance_reason"] or cat_info["en"]),
        ).strip()
        lines.append(
            f"![Nano Banana 3 layering showcase: {summary_alt} (@{case['author']})]({img_src})"
        )
        lines.append("")

    layer_features = ", ".join(case["recipe"]["layer_features"]) or "—"
    layer_count = ", ".join(case["recipe"]["layer_count"]) or "—"
    metrics = case["metrics"]

    summary_en = case.get("summary_en") or case["relevance_reason"] or "—"
    summary_zh = case.get("summary_zh") or ""
    summary_lines = [summary_en]
    if summary_zh:
        summary_lines.extend(["", summary_zh])

    lines.extend(
        [
            "## Metadata",
            "",
            f"- **Author**: `@{case['author']}`",
            f"- **Source**: {case['source']} ([Original Post]({case['source_url']}))",
            f"- **Category**: {cat_info['en']} / {cat_info['zh']}",
            f"- **Created**: {case['created_at'] or '—'}",
            f"- **Added**: {case['added']}",
            (
                f"- **Heat / Metrics**: {case['heat_percentile']:.1f} percentile · "
                f"{metrics['likes']} likes · {metrics['views']} views"
            ),
            f"- **NB3 Layer Features**: {layer_features}",
            f"- **Layer Count**: {layer_count}",
            "",
            "## Summary",
            "",
            *summary_lines,
            "",
            "## Original Post",
            "",
        ]
    )

    post_text = case["text"].strip()
    if post_text:
        for post_line in post_text.splitlines():
            lines.append(f"> {post_line}" if post_line.strip() else ">")
    else:
        lines.append("> —")
    lines.append("")

    lines.append("## Prompt")
    lines.append("")
    if case["prompt"]:
        fence = "````" if "```" in case["prompt"] else "```"
        lines.append(f"{fence}text")
        lines.append(case["prompt"])
        lines.append(fence)
    else:
        lines.append(NO_VERBATIM_PROMPT_MSG)
        lines.append("")
        lines.append(reproduce_workflow_line(case["category"], recipes_en or []))
    lines.append("")

    if all_cases:
        related = [
            c
            for c in all_cases
            if c["slug"] != case["slug"] and c["category"] == case["category"]
        ][:3]
        if len(related) < 3:
            used_slugs = {case["slug"], *(c["slug"] for c in related)}
            related.extend(
                [c for c in all_cases if c["slug"] not in used_slugs][: 3 - len(related)]
            )
        if related:
            lines.append("## Related Nano Banana 3 Layering Cases")
            lines.append("")
            for rel in related:
                rel_summary = re.sub(
                    r"\s+",
                    " ",
                    (rel.get("summary_en") or rel["relevance_reason"] or rel["category"]),
                ).strip()
                lines.append(
                    f"- [@{rel['author']} — {rel_summary}](./{rel['slug']}.md)"
                )
            lines.append("")

    return "\n".join(lines)


def render_cases_json(cases: list[dict[str, Any]], build_date: str) -> str:
    public_cases: list[dict[str, Any]] = []
    for case in cases:
        public_cases.append(
            {
                "id": case["id"],
                "slug": case["slug"],
                "source": case["source"],
                "source_url": case["source_url"],
                "author": case["author"],
                "text": case["text"],
                "created_at": case["created_at"],
                "added": case["added"],
                "heat_percentile": case["heat_percentile"],
                "metrics": case["metrics"],
                "has_video": case["has_video"],
                "category": case["category"],
                "case_type": case["case_type"],
                "relevance_reason": case["relevance_reason"],
                "summary_en": case["summary_en"],
                "summary_zh": case["summary_zh"],
                "prompt": case["prompt"],
                "prompt_partial": case["prompt_partial"],
                "recipe": case["recipe"],
                "image": case["image"],
            }
        )
    payload = {
        "generated_at": build_date,
        "count": len(public_cases),
        "cases": public_cases,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def render_llms_txt(
    cases: list[dict[str, Any]],
    ecosystem: dict[str, Any],
    build_date: str,
    faq_data: dict[str, Any] | None = None,
) -> str:
    tools = sorted(
        ecosystem.get("tools", []),
        key=lambda t: (-int(t.get("stars") or 0), str(t.get("full_name") or "")),
    )
    counts = {c["key"]: 0 for c in CATEGORIES}
    for case in cases:
        counts[case["category"]] += 1

    lines: list[str] = [
        "# Awesome Nano Banana 3 Layers",
        "",
        "> Curated directory of Google Nano Banana 3 native layering showcases, open-source tools, and copy-ready prompt recipes.",
        "",
        f"- Updated: {build_date}",
        f"- Total Core Cases: {len(cases)}",
        f"- Open-Source Tools: {len(tools)}",
        "",
        "## Primary Entry Points",
        "",
        "- [README.md](./README.md): English main showcase gallery",
        "- [README.zh-CN.md](./README.zh-CN.md): Simplified Chinese showcase gallery",
        "- [data/cases.json](./data/cases.json): Structured JSON of all curated layering cases",
        "- [data/ecosystem.json](./data/ecosystem.json): Open-source layering tools and official Google references",
        "- [data/layering-recipes.md](./data/layering-recipes.md): 4 copy-ready Nano Banana 3 layering prompt templates",
        "",
        "## Multilingual READMEs",
        "",
        *[f"- [{entry['readme']}](./{entry['readme']}): {entry['label']}" for entry in LANGUAGES],
        "",
        "## Categories",
        "",
    ]
    for cat in CATEGORIES:
        cnt = counts[cat["key"]]
        if cnt > 0:
            lines.append(f"- {cat['en']} ({cat['key']}): {cnt} cases")
    lines.append("")

    lines.append("## Open-Source Tools")
    lines.append("")
    for tool in tools:
        lines.append(
            f"- [{tool.get('full_name', '')}]({tool.get('url', '')}): {tool.get('one_liner_en', '')}"
        )
    lines.append("")

    en_faq_items = ((faq_data or {}).get("en") or {}).get("items") or []
    if en_faq_items:
        lines.append("## Frequently Asked Questions (Quick Facts)")
        lines.append("")
        for item in en_faq_items:
            lines.append(f"### {item['q']}")
            lines.append("")
            lines.append(item["a"])
            lines.append("")

    lines.append("## SEO Metadata")
    lines.append("")
    lines.append(
        "- [docs/github-seo-metadata.md](./docs/github-seo-metadata.md): "
        "GitHub repository topics, social preview metadata, and multilingual SEO keywords"
    )
    lines.append("")

    lines.append("## Cases")
    lines.append("")
    for case in cases:
        reason = truncate_one_line(
            case.get("summary_en") or case["relevance_reason"] or case["text"], 90
        )
        lines.append(
            f"- [@{case['author']}](./cases/{case['slug']}.md) [{case['category']}]: {reason}"
        )
    lines.append("")

    return "\n".join(lines)


def run_ffmpeg_convert(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg",
        "-y",
        "-loglevel",
        "error",
        "-i",
        str(src),
        "-vf",
        "scale='min(640,iw)':-2",
        "-frames:v",
        "1",
        "-q:v",
        "3",
        str(dst),
    ]
    subprocess.run(cmd, check=True)


def run_ffmpeg_mosaic(poster_paths: list[Path], dst: Path) -> None:
    if not poster_paths:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    # Pad/repeat up to 12 tiles for a 4x3 mosaic
    tiles = [poster_paths[i % len(poster_paths)] for i in range(12)]
    cmd: list[str] = ["ffmpeg", "-y", "-loglevel", "error"]
    for t in tiles:
        cmd.extend(["-i", str(t)])

    filter_parts: list[str] = []
    inputs_labels: list[str] = []
    for i in range(12):
        filter_parts.append(
            f"[{i}:v]scale=320:180:force_original_aspect_ratio=increase,"
            f"crop=320:180,setsar=1[v{i}]"
        )
        inputs_labels.append(f"[v{i}]")

    layout = "|".join(
        f"{(i % 4) * 320}_{(i // 4) * 180}" for i in range(12)
    )
    filter_parts.append(
        f"{''.join(inputs_labels)}xstack=inputs=12:layout={layout}[out]"
    )
    cmd.extend(
        [
            "-filter_complex",
            ";".join(filter_parts),
            "-map",
            "[out]",
            "-frames:v",
            "1",
            "-q:v",
            "3",
            str(dst),
        ]
    )
    subprocess.run(cmd, check=True)


def check_outputs(
    repo_dir: Path,
    expected_files: dict[str, str],
    expected_asset_names: set[str] | None = None,
) -> int:
    mismatches = 0
    for rel_path, expected_content in sorted(expected_files.items()):
        target = repo_dir / rel_path
        if not target.is_file():
            print(f"[CHECK FAIL] Missing file: {rel_path}", file=sys.stderr)
            mismatches += 1
            continue
        actual_content = target.read_text(encoding="utf-8")
        if actual_content != expected_content:
            print(f"[CHECK FAIL] Content mismatch: {rel_path}", file=sys.stderr)
            diff = difflib.unified_diff(
                actual_content.splitlines(keepends=True),
                expected_content.splitlines(keepends=True),
                fromfile=f"disk/{rel_path}",
                tofile=f"expected/{rel_path}",
                n=2,
            )
            for dline in list(diff)[:40]:
                sys.stderr.write(dline)
            mismatches += 1

    cases_dir = repo_dir / "cases"
    if cases_dir.is_dir():
        expected_case_names = {
            Path(p).name for p in expected_files if p.startswith("cases/")
        }
        for existing in sorted(cases_dir.glob("*.md")):
            if existing.name not in expected_case_names:
                print(
                    f"[CHECK FAIL] Unexpected extra case file: cases/{existing.name}",
                    file=sys.stderr,
                )
                mismatches += 1

    if expected_asset_names is not None:
        assets_cases_dir = repo_dir / "assets" / "cases"
        if assets_cases_dir.is_dir():
            for existing_img in sorted(assets_cases_dir.glob("*.jpg")):
                if existing_img.name not in expected_asset_names:
                    print(
                        f"[CHECK FAIL] Unexpected extra asset image: assets/cases/{existing_img.name}",
                        file=sys.stderr,
                    )
                    mismatches += 1
            for expected_img in sorted(expected_asset_names):
                if not (assets_cases_dir / expected_img).is_file():
                    print(
                        f"[CHECK FAIL] Missing asset image: assets/cases/{expected_img}",
                        file=sys.stderr,
                    )
                    mismatches += 1

    if mismatches > 0:
        print(f"Check failed with {mismatches} mismatch(es).", file=sys.stderr)
        return 1
    print(f"Check passed: {len(expected_files)} files match.")
    return 0


def main() -> int:
    args = parse_args()
    repo_dir = Path.cwd()
    site_json_path = Path(args.site_json)
    media_dir = Path(args.media_dir)

    ecosystem_path = repo_dir / "data" / "ecosystem.json"
    recipes_en_path = repo_dir / "data" / "layering-recipes.md"
    summaries_path = repo_dir / "data" / "summaries.json"
    faq_path = repo_dir / "data" / "i18n" / "faq.json"
    cases_json_path = repo_dir / "data" / "cases.json"

    site_data = load_json(site_json_path)
    ecosystem = load_json(ecosystem_path)
    recipes_en = parse_recipes(recipes_en_path)
    summaries_map: dict[str, dict[str, str]] = (
        load_json(summaries_path) if summaries_path.is_file() else {}
    )
    faq_data: dict[str, Any] = load_json(faq_path) if faq_path.is_file() else {}

    manifest_path = media_dir / "manifest.json"
    manifest_map: dict[str, dict[str, Any]] = {}
    if manifest_path.is_file():
        manifest_raw = load_json(manifest_path)
        items = (
            manifest_raw
            if isinstance(manifest_raw, list)
            else manifest_raw.get("items", manifest_raw.get("cases", []))
        )
        for item in items:
            if isinstance(item, dict) and item.get("id"):
                manifest_map[str(item["id"])] = item

    existing_by_id, existing_by_url = load_existing_added_dates(cases_json_path)
    cases = prepare_cases(
        site_data=site_data,
        manifest_map=manifest_map,
        media_dir=media_dir,
        existing_by_id=existing_by_id,
        existing_by_url=existing_by_url,
        build_date=args.date,
        summaries_map=summaries_map,
    )

    local_posters = [
        c["_local_poster_path"] for c in cases if c["_local_poster_path"] is not None
    ]
    has_mosaic = len(local_posters) > 0

    expected_files: dict[str, str] = {
        "data/cases.json": render_cases_json(cases, args.date),
        "llms.txt": render_llms_txt(cases, ecosystem, args.date, faq_data=faq_data),
    }
    for entry in LANGUAGES:
        code = entry["code"]
        recipes_path = repo_dir / entry["recipes"]
        lang_recipes = parse_recipes(recipes_path) or recipes_en
        i18n_path = repo_dir / "data" / "i18n" / f"{code}.json"
        i18n_data = (
            load_json(i18n_path)
            if code not in ("en", "zh-CN") and i18n_path.is_file()
            else None
        )
        expected_files[entry["readme"]] = render_readme(
            code,
            cases,
            ecosystem,
            lang_recipes,
            args.date,
            has_mosaic,
            i18n=i18n_data,
            recipes_rel=entry["recipes"],
            faq_entry=faq_data.get(code),
        )
    for case in cases:
        expected_files[f"cases/{case['slug']}.md"] = render_case_page(
            case, recipes_en=recipes_en, all_cases=cases
        )

    expected_asset_names = {
        f"{case['slug']}.jpg"
        for case in cases
        if case["_local_poster_path"] is not None
    }

    if args.check:
        return check_outputs(
            repo_dir, expected_files, expected_asset_names=expected_asset_names
        )

    # Write media assets and clean stale case images
    cases_assets_dir = repo_dir / "assets" / "cases"
    cases_assets_dir.mkdir(parents=True, exist_ok=True)
    for old_img in cases_assets_dir.glob("*.jpg"):
        if old_img.name not in expected_asset_names:
            old_img.unlink()
    import hashlib
    by_cat_imgs: dict[str, list[Path]] = {}
    seen_hashes: set[str] = set()
    for case in cases:
        src_poster = case["_local_poster_path"]
        if src_poster is not None:
            dst_img = cases_assets_dir / f"{case['slug']}.jpg"
            try:
                run_ffmpeg_convert(src_poster, dst_img)
            except subprocess.CalledProcessError:
                shutil.copy2(src_poster, dst_img)
            # Deduplicate identical promo thumbnails and skip near-black frames for the hero mosaic
            h = hashlib.md5(dst_img.read_bytes()).hexdigest()
            if h not in seen_hashes and dst_img.stat().st_size >= 12000:
                seen_hashes.add(h)
                by_cat_imgs.setdefault(case["category"], []).append(dst_img)

    # Pick 12 visually diverse tiles round-robin across character -> design -> scene3d -> workflow
    generated_case_images: list[Path] = []
    mosaic_order = ["character", "design", "scene3d", "diagram", "workflow"]
    idx_map = {k: 0 for k in mosaic_order}
    while len(generated_case_images) < 12:
        progressed = False
        for k in mosaic_order:
            lst = by_cat_imgs.get(k, [])
            if idx_map[k] < len(lst):
                generated_case_images.append(lst[idx_map[k]])
                idx_map[k] += 1
                progressed = True
                if len(generated_case_images) >= 12:
                    break
        if not progressed:
            break

    if generated_case_images:
        mosaic_dst = repo_dir / "assets" / "_readme" / "mosaic.jpg"
        run_ffmpeg_mosaic(generated_case_images, mosaic_dst)

    # Clean stale case markdown files before writing
    cases_dir = repo_dir / "cases"
    cases_dir.mkdir(parents=True, exist_ok=True)
    expected_case_names = {
        Path(p).name for p in expected_files if p.startswith("cases/")
    }
    for old_md in cases_dir.glob("*.md"):
        if old_md.name not in expected_case_names:
            old_md.unlink()

    # Write all generated text files
    for rel_path, content in expected_files.items():
        target = repo_dir / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    print(
        f"Built repository: {len(cases)} core cases, "
        f"{len(generated_case_images)} mosaic tiles."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
