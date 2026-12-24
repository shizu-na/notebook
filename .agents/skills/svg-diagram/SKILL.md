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

## 1. 図に残す情報を決める

[DESIGN.md](../../../DESIGN.md) の配色、実寸、図注、操作部の基準を使います。本文のどの問いを解く図か、固定する量と変える量、読み取ってほしい結論を先に決めます。長い説明は HTML に移し、複雑な処理は段階図と全体図で対応させます。

* ラベル・通常線は `currentColor`、主経路は `var(--note-pen)`、比較は `var(--note-compare)` を基本にします。破線や直接ラベルも使います。背景やアクセントの固定色を全モードに使い回しません。
* 試作の CSS は読み込みページが限定されています。対象 HTML で変数を確認し、未定義なら共通定義を読み込むか、`var(--note-pen, currentColor)` のような代替値と線種を指定します。透明な面は重なった状態も確認します。

## 2. レイアウト・可読性・重なり防止のチェック

1. **サイズとレスポンシブ指定：**

    * `<figure>` 内の SVG に `viewBox`、上限幅、`max-width:100%;height:auto`、`role="img"` と内容を伝える `aria-label` を付けます。装飾だけの図は読み上げ対象から外します。図注は左寄せの正体で、本文と一致する図番号と結論を `<figcaption>` に書きます。
    * 文字サイズは「指定値 × 表示幅 ÷ viewBox 幅」で見積もり、変形がある場合は描画後の寸法も確認します。主ラベル 14〜16px、補助 12px 以上が目安です。縮みすぎる場合は図外説明・縦配置・分割・拡大表示を検討します。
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

XML の検査後、生成ページでも画面幅 360・768・1280px を目安に両配色を確認します。図中文字の切れ、矢印の向き、軸・単位・数値と本文の一致を確かめます。操作できる図は初期値、端点、リセット、キーボード、静止状態も検証し、計算結果と読み上げ内容を照合します。実寸で未確認の項目は明記します。
