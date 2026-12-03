---
name: svg-diagram
description: >-
  Creates and reviews inline SVG technical diagrams for MkDocs Material learning
  notes with guaranteed light/dark mode legibility, clean coordinate layout, and
  valid XML. Use when adding, redrawing, or fixing SVG figures (timelines,
  circuits, pipelines, architecture maps, state machines) in Markdown articles.
---

# SVG 図解作成・レビュー手順（MkDocs Material 両モード対応）

本リポジトリの Markdown 記事へインライン `<svg>` 図解を追加・修正する際の設計基準と検証手順です。基本規約は [AGENTS.md](../../../AGENTS.md) に従います。

---

## 1. ライト・ダーク両モード対応の配色パレット

背景の `#ffffff` 固定や、ダークモードで沈む暗文字・暗色アクセント（`#1e293b`・`#475569`・`#2563eb`・`#059669`・`#b45309`・`#7e22ce`・`#dc2626` 等）は使用しません。以下のパレットを基準にします。

| 用途 | ストローク／文字色 | 塗りつぶし（半透明ベース） |
| :--- | :--- | :--- |
| 本文文字・通常線 | `currentColor` | なし（補助枠は `rgba(128, 128, 128, 0.06)`） |
| 主アクセント（インディゴ） | `#6366f1` | `rgba(99, 102, 241, 0.08)` 〜 `0.20` |
| 正常・成功・成立（グリーン） | `#10b981` | `rgba(16, 185, 129, 0.08)` 〜 `0.24` |
| 注意・待機・中立強調（アンバー） | `#d97706` | `rgba(245, 158, 11, 0.08)` 〜 `0.24` |
| 警告・エラー・ボトルネック（レッド） | `#ef4444` | `rgba(239, 68, 68, 0.08)` 〜 `0.24` |
| 上位層・補助アクセント（パープル） | `#a855f7` | `rgba(168, 85, 247, 0.10)` 〜 `0.20` |
| 無効・NOP・非活性（スレート） | `#94a3b8` | `rgba(148, 163, 184, 0.16)` 〜 `0.22` |

---

## 2. レイアウト・可読性・重なり防止のチェック

1. **サイズとレスポンシブ指定：**
   * `<figure style="text-align: center; margin: 1.5em 0;">` で囲み、`<svg viewBox="0 0 W H" width="100%" style="max-width: 580px; height: auto; font-family: system-ui, -apple-system, sans-serif;" role="img" aria-label="図の概要">` を基本にする（横幅 `W` は 560〜640 程度が読みやすい）。
   * 図キャプションは `<figcaption style="font-size: 0.88em; opacity: 0.85;">図X-Y-N：...</figcaption>` で統一し、本文からの参照番号と一致させる。
2. **文字と線の重なり・途中切れ防止（テキスト幅の事前検算）：**
   * `<text>` の折り返し行の字下げに先頭半角スペースを使わず、`x` 座標を明示的に指定する。
   * 矢印や破線がテキストを横切らないよう、線を分割するかラベル用の余白帯を確保する。
   * 全角1文字 `≈ font-size × 1.0`・半角1文字 `≈ font-size × 0.6` でテキスト描画幅を見積もり、ボックス枠・プロット端・隣接する直線／縦線と干渉したり途中で切れたりしないことを Python で確認する。
   * 図の中に本文で未説明の略語・未記載の数値を先出ししない。
   * `<marker id="...">` の `id` は同一ページ内の他 SVG と衝突しないよう、節番号や用途の接頭辞（例：`arr-06-ooo`）を付ける。
3. **XML エスケープとリスト内配置：**
   * `<text>` 内の `<`・`>`・`&` は必ず `&lt;`・`&gt;`・`&amp;` へエスケープする。
   * 番号付きリストの途中に `<figure>...</figure>` を挟む場合は、ブロック内の空行を除いたうえで全行を **4 スペース** インデントして番号リセットを防ぐ（可能ならリストの外に置く）。

---

## 3. 作図後の検証

保存後、以下のコマンドで対象ファイルのすべての `<svg>` が妥当な XML であり、図番号に欠番・重複がないことを確認します。

```bash
python -c "import pathlib, re, xml.etree.ElementTree as ET; t=pathlib.Path('<対象ファイル>').read_text(encoding='utf-8'); svgs=re.findall(r'<svg[\s\S]*?</svg>', t); [ET.fromstring(s) for s in svgs]; print('valid SVGs:', len(svgs))"
```

あわせて `python -m mkdocs build --strict` を実行し、生成 HTML で図が崩れていないことを確認します。
