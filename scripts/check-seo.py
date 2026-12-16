#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""站点技术 SEO 自检：标题长度、描述、canonical 唯一性、JSON-LD 可解析、sitemap 与文件一致。

用法: python3 scripts/check-seo.py
退出码 0 表示全部通过；非 0 表示存在阻塞问题。
"""
import glob
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SITE = "https://niubideren111.github.io/Fishing-Arcade-Hall"

errors = []
warnings = []


def read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


def check_pages():
    pages = sorted(p for p in glob.glob(os.path.join(DOCS, "**", "*.html"), recursive=True))
    canonicals = {}
    for path in pages:
        rel = os.path.relpath(path, DOCS)
        if os.path.basename(path).startswith("google"):
            continue
        html = read(path)
        title = re.search(r"<title>(.*?)</title>", html, re.S)
        desc = re.search(r'<meta name="description" content="(.*?)">', html, re.S)
        canon = re.search(r'<link rel="canonical" href="(.*?)">', html, re.S)
        h1 = len(re.findall(r"<h1[ >]", html))
        if not title or not title.group(1).strip():
            errors.append(rel + ": 缺少 title")
        elif len(title.group(1)) > 70:
            warnings.append(rel + ": title " + str(len(title.group(1))) + " 字符，建议 60-70 以内")
        if not desc or not desc.group(1).strip():
            errors.append(rel + ": 缺少 meta description")
        elif len(desc.group(1)) > 160:
            warnings.append(rel + ": description " + str(len(desc.group(1))) + " 字符，建议 160 以内")
        if h1 != 1:
            errors.append(rel + ": h1 数量为 " + str(h1) + "，应为 1")
        is_redirect = 'http-equiv="refresh"' in html
        if canon and not is_redirect:
            href = canon.group(1)
            if not href.startswith("https://"):
                errors.append(rel + ": canonical 必须是绝对地址 (" + href + ")")
            canonicals.setdefault(href, []).append(rel)
            if "404" in rel:
                errors.append(rel + ": 404 页不应有 canonical")
        elif not canon and os.path.basename(path) != "404.html":
            warnings.append(rel + ": 无 canonical")
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(m.group(1))
            except Exception as exc:
                errors.append(rel + ": JSON-LD 解析失败: " + str(exc))
        for img in re.findall(r"<img[^>]*>", html):
            if "alt=" not in img:
                warnings.append(rel + ": 图片缺少 alt")
    for href, files in canonicals.items():
        if len(files) > 1:
            errors.append("canonical 重复: " + href + " -> " + ", ".join(files))


def check_sitemap():
    sm = os.path.join(DOCS, "sitemap.xml")
    if not os.path.exists(sm):
        errors.append("缺少 docs/sitemap.xml")
        return
    xml = read(sm)
    for loc in re.findall(r"<loc>(.*?)</loc>", xml):
        if not loc.startswith(SITE):
            warnings.append("sitemap 中的 URL 不在站点域名下: " + loc)
            continue
        rel = loc[len(SITE):].lstrip("/")
        if rel.endswith("/"):
            target = os.path.join(DOCS, rel, "index.html")
        else:
            target = os.path.join(DOCS, rel)
        if not os.path.exists(target):
            errors.append("sitemap 指向不存在的文件: " + loc)


def check_robots():
    rb = os.path.join(DOCS, "robots.txt")
    if not os.path.exists(rb):
        errors.append("缺少 docs/robots.txt")
        return
    if "Sitemap:" not in read(rb):
        errors.append("robots.txt 未声明 Sitemap")


if __name__ == "__main__":
    check_pages()
    check_sitemap()
    check_robots()
    for w in warnings:
        print("WARN  " + w)
    for e in errors:
        print("ERROR " + e)
    print("检查完成: " + str(len(errors)) + " 个错误, " + str(len(warnings)) + " 个警告")
    sys.exit(1 if errors else 0)
