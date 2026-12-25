# 学習ノート（notebook）

数学、計算機システム、および数理と制度が交差する応用領域（会計・法務・リスク・金融）について、大学初年級の基礎から現代の理論・構造までを体系的にまとめた学習ノートです。[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) で構築し、GitHub Pages で公開しています。

**公開サイト:** https://shizu-na.github.io/notebook/

---

## 収録テーマ（全3テーマ・215節）

| テーマ | 分野 | 構成 | 概要 |
| --- | --- | :---: | --- |
| **[4次元以上を見るための幾何学とトポロジー](https://shizu-na.github.io/notebook/seeing-4d/)** | 幾何学・トポロジー | 全7部・24節 | 射影・特異点・断面スライス・鏡映群・立体射影・四元数・ホップ束・動的トポロジーを通じて、$\mathbb{R}^4$ と $S^3$ の構造を体系的に理解するカリキュラム |
| **[現代の会計・法務・リスク・金融を読み解くための数理と制度](https://shizu-na.github.io/notebook/finance-law-math/)** | 金融・保険数理・会計・法務 | 全10部・95節 | 確率・統計・最適化と経済・会計・法学を土台に、税制・不動産・家族法・生保・年金・損保数理・金融工学までを数理モデル・法制度の趣旨・限界と補正の3視点で整理するカリキュラム |
| **[現代の計算機システムを読み解くための構造と設計](https://shizu-na.github.io/notebook/cs-systems/)** | 計算機科学・システム設計 | 全12部・96節 | ハードウェア制約・バイナリ・コンパイラ・GC・OS・並行性・ネットワーク・圧縮・暗号・Web保護・DBMS・仮想化・分散システムと信頼性工学を横断的に整理するカリキュラム |

---

## 本ノートの特徴・読み方

* **第0部からの積み上げ構成：** 各テーマで必要となる共通の抽象概念や計算道具を第0部でゼロから整備しており、どのテーマからでも独立して読み進められます。
* **問いから始める学習：** 具体例と定義を行き来しながら、導出や前提、成り立たない場合まで扱います。節末の問いで理解を確かめられます。
* **図解と実行環境：** SVG 図解による視覚的な補足に加え、一部の節ではブラウザ上でそのまま Python コードを実行して数値実験を追体験できます（Pyodide）。また、長時間の閲覧に合わせてライトモードと暖色系ダークモードを切り替えられます。

---

## リポジトリ構成

```text
docs/
  index.md             サイトのトップページ
  seeing-4d/           4次元以上を見るための幾何学とトポロジー（全7部・24節）
  finance-law-math/    会計・法務・リスク・金融の数理と制度（全10部・95節）
  cs-systems/          現代の計算機システムを読み解くための構造と設計（全12部・96節）
  javascripts/         MathJax・Pyodide 実行 UI 設定
  stylesheets/         カスタムスタイル（数式スクロール・引用枠・ダークモード配色）
scripts/
  notebook.py          原稿の保存・比較・整形・検証
  fix_md.py            Markdown・数式記法の自動整形＆構文チェック
  merge_md.py          テーマ内の Markdown を1ファイルに結合
mkdocs.yml             MkDocs Material 設定・ナビゲーション定義
AGENTS.md              執筆・校正・レビュー・公開チェック基準
WORKFLOW.md            読者の指摘への対応・分担と引き継ぎ
```

---

<details>
<summary><strong>ローカル確認・執筆者向けコマンド集</strong></summary>

ターミナル（PowerShell 等）でリポジトリルートにいる状態で実行します。

### 1. 読者の指摘・記事の改稿・検証

[作業ガイド](WORKFLOW.md) に、小さな指摘の直し方、連続して改稿する手順、途中で区切る場合の引き継ぎ、検査コマンドをまとめています。AI の種類を問わず、まずこのファイルと [AGENTS.md](AGENTS.md) を参照できます。

```bash
python scripts/notebook.py check cs-systems/0/0-13.md
python scripts/notebook.py verify --changed
```

### 2. 厳格ビルド確認 ＆ ローカルプレビュー

```powershell
python -m mkdocs build --strict
python -m mkdocs serve
```

ローカルプレビューは `http://127.0.0.1:8000/notebook/` で確認できます（終了は `Ctrl + C`）。

### 3. 公開（コミット ＆ push）

```powershell
git status
git add <対象ファイル>
git commit -m "更新内容"
git push origin main
```

push 後 1〜2 分で GitHub Pages（https://shizu-na.github.io/notebook/）へ自動デプロイされます。

### 4. テーマ内の Markdown を1ファイルに結合

```powershell
python scripts/merge_md.py seeing-4d   # output/seeing-4d_all.md に出力
python scripts/merge_md.py --all    # すべてのテーマを結合
```

### 5. 新しいテーマを追加する手順

1. `docs/<テーマ名>/index.md` と各節ファイルを作成する
2. `mkdocs.yml` の `nav:` に項目を追加する
3. `docs/index.md` と本 `README.md` のテーマ一覧に追記する
4. `python scripts/notebook.py verify <テーマ名>` → コミット＆push を実行する

</details>
