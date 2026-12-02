---
name: publish-check
description: >-
  Runs the pre-publish verification workflow for MkDocs Material articles in
  this repository: auto-formatting (fix_md.py), cross-reference linking
  (link_refs.py), strict build (mkdocs build --strict), and generated HTML/SVG/LF
  auditing. Use before committing or pushing updated Markdown articles.
---

# 公開・push 前検証スキル（ビルド＋HTML 監査）

記事の追加・更新後、コミット・push の前に抜け漏れなく品質検証を行うための手順です。基本規約は [AGENTS.md](../../../AGENTS.md) 第 6 節に従います。

---

## 実行手順

1. **自動整形（および必要に応じた相互参照リンク付与）**

   ```bash
   python scripts/fix_md.py <対象パス>
   ```

   * 新規執筆で素の節番号（`0-2節`・`第1部` 等）を書いた場合は、必要に応じて `python scripts/link_refs.py --dry-run <対象パス>` で差分を確認してから付与する。
   * 太字（`**`）の片割れ警告が **0 件** であることを確認する。

2. **ナビゲーションと目次の同期確認**
   * ファイルの追加・削除・タイトル変更があった場合、`mkdocs.yml` の `nav:`、該当テーマの `index.md`、ルート `docs/index.md` の総節数、`README.md`、前後節からの参照表記が一致しているか確認する。

3. **厳格モードでのビルド確認**

   ```bash
   python -m mkdocs build --strict
   ```

   * エラー・リンク切れ警告が **0 件** で完了することを確認する。

4. **同梱スクリプトによる生成 HTML・SVG・LF の一括監査**

   ```bash
   python .agents/skills/publish-check/scripts/audit_html.py <対象Markdownパス1> [<対象Markdownパス2> ...]
   ```

   以下を自動検査し、すべての項目が問題ない（終了コード 0）ことを確認します。
   * Markdown の改行コードが LF 統一（CRLF 0 件）であること
   * 誇張・AI 調の禁止表現（`——`・`――`・`極めて`・`圧倒的`・`完璧に`・`の罠`・`王道`・`功罪`・`★`）が 0 件であること
   * インライン `<svg>` がすべて妥当な XML であること
   * 生成 HTML（`site/.../index.html`）に未変換の `**`・数式内 `>` 混入・`<details>` の開閉不一致がないこと
   * 図番号（`図X-Y-N` 等）の一覧を目視確認し、欠番・重複がないこと

5. **コミット・push（ユーザーから依頼された場合のみ）**
   * `git status -s` で他章・他テーマの作業中ファイルが混入していないか確認し、変更対象ファイルのみをステージングしてコミット・push する。
