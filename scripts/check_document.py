#!/usr/bin/env python3
"""檢查產品需求定義文件的結構。用法：python3 check_document.py <檔案.html>

只檢查程式能確定的項目。內容是否合理、章節之間是否矛盾，仍要人工閱讀。
"""
import re
import sys
from html.parser import HTMLParser

SECTIONS = [
    ("1", r"問題"),
    ("2", r"設計方向"),
    ("3", r"架構"),
    ("4", r"項目"),
    ("5", r"頁面|畫面"),
    ("6", r"設計規範"),
    ("7", r"待確認"),
]
SUBSECTIONS = {
    "1": ["成功指標"],
    "2": ["設計原則", "設計邊界"],
    "3": ["核心流程"],
    "4": ["第一優先"],
    "5": ["頁面清單", "例外狀態"],
    "7": ["工時", "需要決定"],
}
TAGS = {"假設", "建議", "待確認"}
HOURS_PER_DAY = 8
RANGE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:[–—~～-]\s*(\d+(?:\.\d+)?))?")


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings, self.cells, self.tags, self.hours = [], [], [], []
        self.images, self.inline_styles, self.classes = [], [], set()
        self.section, self.capture = "", []
        self.in_hours, self.row = False, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        self.classes.update(classes)
        if a.get("style"):
            self.inline_styles.append(a["style"])
        if tag == "img":
            self.images.append(a)
            # 圖片也算內容，避免只放圖的儲存格被當成空白
            for item in self.capture:
                item[1].append("[圖]")
        if tag == "table" and a.get("id") == "hours":
            self.in_hours = True
        if tag == "tr" and self.in_hours:
            self.row = {"sum": "sum" in classes, "cells": []}
        if tag in ("h2", "h3", "th", "td") or (tag == "span" and "tag" in classes):
            self.capture.append([tag, []])
        elif tag == "span":
            # 一般 span 也要配對，否則結尾標籤會提早結束 .tag 的擷取
            self.capture.append(["span-plain", []])

    def handle_data(self, data):
        for item in self.capture:
            item[1].append(data)

    def handle_endtag(self, tag):
        if tag == "table":
            self.in_hours = False
        if tag == "tr" and self.row is not None:
            self.hours.append(self.row)
            self.row = None
        if tag not in ("h2", "h3", "th", "td", "span") or not self.capture:
            return
        kind, parts = self.capture.pop()
        text = " ".join("".join(parts).split())
        if kind == "h2":
            match = re.match(r"(\d+)\.", text)
            self.section = match.group(1) if match else ""
            self.headings.append(("h2", self.section, text))
        elif kind == "h3":
            self.headings.append(("h3", self.section, text))
        elif kind in ("th", "td"):
            self.cells.append((self.section, text))
            if self.row is not None:
                self.row["cells"].append(text)
        elif kind == "span":
            self.tags.append(text)


def parse_range(text):
    match = RANGE.search(text)
    if not match:
        return None
    low = float(match.group(1))
    return low, float(match.group(2) or low)


def check_hours(rows, errors, warnings):
    body = [r for r in rows if len(r["cells"]) >= 2 and not r["sum"]][1:]  # 第一列是表頭
    total = next((r for r in rows if r["sum"]), None)
    if not body or not total:
        errors.append("工時表需要 id=\"hours\"、至少一個項目，以及 class=\"sum\" 的合計列")
        return
    ranges = []
    for row in body:
        value = parse_range(row["cells"][1])
        if value is None:
            errors.append(f"工時「{row['cells'][0]}」沒有數字")
        else:
            if value[0] > value[1]:
                errors.append(f"工時「{row['cells'][0]}」的低值大於高值")
            ranges.append(value)
    expected = (sum(r[0] for r in ranges), sum(r[1] for r in ranges))
    actual = parse_range(total["cells"][1])
    if actual != expected:
        errors.append(f"工時合計應為 {expected[0]:g}–{expected[1]:g}，目前是「{total['cells'][1]}」")
    days = parse_range(total["cells"][2]) if len(total["cells"]) > 2 else None
    if days and any(abs(d - h / HOURS_PER_DAY) > 1 for d, h in zip(days, expected)):
        warnings.append(f"工作天與每天 {HOURS_PER_DAY} 小時的換算不符：「{total['cells'][2]}」")


def check(source):
    errors, warnings = [], []
    doc = Document()
    doc.feed(source)

    left = sorted(set(re.findall(r"\{\{.*?\}\}", source)))
    if left:
        errors.append(f"還有 {len(left)} 種欄位未填：" + "、".join(left[:5]))

    h2 = [(n, t) for level, n, t in doc.headings if level == "h2" and n]
    numbers = [n for n, _ in h2]
    if numbers != [n for n, _ in SECTIONS]:
        errors.append("章節應依序為 1–7，目前是：" + ("、".join(numbers) or "無"))
    for number, pattern in SECTIONS:
        title = next((t for n, t in h2 if n == number), None)
        if title and not re.search(pattern, title):
            warnings.append(f"第 {number} 節標題與預期不同：「{title}」")
    for number, names in SUBSECTIONS.items():
        titles = [t for level, n, t in doc.headings if level == "h3" and n == number]
        for name in names:
            if not any(name in t for t in titles):
                warnings.append(f"第 {number} 節沒有「{name}」小節，請確認是否刻意省略")

    empty = [s for s, text in doc.cells if not text]
    if empty:
        errors.append(f"有 {len(empty)} 個空白儲存格，位於第 {'、'.join(sorted(set(empty)))} 節")
    if "sitemap" not in doc.classes:
        warnings.append("沒有架構圖（.sitemap）")
    unknown = sorted({t for t in doc.tags if t not in TAGS})
    if unknown:
        warnings.append("未定義的狀態標示：" + "、".join(unknown))
    if any(re.search(r"#[0-9a-fA-F]{3,8}\b", s) for s in doc.inline_styles):
        errors.append("style 屬性寫死色碼，請改用 CSS 變數")
    for image in doc.images:
        if not (image.get("alt") or "").strip():
            errors.append("有圖片缺少替代文字")
        if not (image.get("src") or "").startswith("data:"):
            warnings.append("圖片未內嵌，單獨分享檔案時可能無法顯示")
    check_hours(doc.hours, errors, warnings)
    return errors, warnings


def main():
    if len(sys.argv) != 2:
        sys.exit("用法：python3 check_document.py <檔案.html>")
    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            errors, warnings = check(file.read())
    except OSError as error:
        sys.exit(f"無法讀取檔案：{error}")
    for message in errors:
        print("錯誤：" + message)
    for message in dict.fromkeys(warnings):
        print("提醒：" + message)
    print(f"共 {len(errors)} 個錯誤、{len(set(warnings))} 個提醒")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
