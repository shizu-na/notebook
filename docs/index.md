---
hide: [toc]
---

<div class="desk-intro" markdown="1">
<span class="desk-label">PERSONAL NOTEBOOK　 /　 03 THEMES</span>

# 学習ノート

ふと気になったことを、手を動かして考えるための個人ノートです。<br>
小さな例から始めて、式の意味や仕組みを一つずつたどります。

</div>

<div class="desk-grid" markdown="1">

<section class="desk-topic" markdown="1">
<svg viewBox="0 0 72 72" width="72" height="72" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><rect x="16" y="16" width="40" height="40" rx="5"/><rect x="24" y="24" width="24" height="24" rx="2" fill="currentColor" fill-opacity=".12"/><path d="M24 8v8 M24 56v8 M8 24h8 M56 24h8"/><path d="M32 8v8 M32 56v8 M8 32h8 M56 32h8"/><path d="M40 8v8 M40 56v8 M8 40h8 M56 40h8"/><path d="M48 8v8 M48 56v8 M8 48h8 M56 48h8"/></svg>
<span class="desk-label">01　 /　 12 部・96 節</span>

## [計算機システム](cs-systems/index.md)

なぜ引き算を、足し算だけで計算できるのか。

2進数から、回路、OS、分散システムへ。

[最初の節を読む →](cs-systems/0/0-1.md)　[目次](cs-systems/index.md)

</section>

<section class="desk-topic" markdown="1">
<svg viewBox="0 0 72 72" width="72" height="72" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M8 12L60 6L66 58L14 66Z M23 24L48 21L51 47L26 51Z M8 12L23 24 M60 6L48 21 M66 58L51 47 M14 66L26 51"/><path d="M23 24L48 21L51 47L26 51Z" fill="currentColor" fill-opacity=".12"/></svg>
<span class="desk-label">02　 /　 7 部・24 節</span>

## [4次元以上の幾何学](seeing-4d/index.md)

4次元の立方体は、どんな影を落とすのか。

身近な影や断面から、射影とトポロジーへ。

[最初の節を読む →](seeing-4d/0/0-1.md)　[目次](seeing-4d/index.md)

</section>

<section class="desk-topic" markdown="1">
<svg viewBox="0 0 72 72" width="72" height="72" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M8 8V62H66 M10 54Q45 51 61 9 M10 54L61 29" /><path stroke-dasharray="3 4" d="M60 12V62"/><circle cx="61" cy="9" r="3" fill="currentColor"/></svg>
<span class="desk-label">03　 /　 10 部・95 節</span>

## [会計・法務・金融の数理](finance-law-math/index.md)

今日の1万円と、来年の1万円は同じ価値か。

利息の計算から、会計・法律・リスクの関係へ。

[最初の節を読む →](finance-law-math/0/0-1.md)　[目次](finance-law-math/index.md)

</section>

</div>

<details markdown="1" class="desk-more">
<summary>テーマを横断して読む</summary>

同じ考え方を別の分野で使う例を集めました。

* **射影**　[高次元の図形を平面に映す操作](seeing-4d/1/1-2.md)と、[最小二乗法でデータに直線を当てはめる操作](finance-law-math/0/0-8.md)を比べます。
* **数の表現**　[計算機で小数を表すときの丸め](cs-systems/0/0-3.md)を踏まえて、[お金の時間価値](finance-law-math/0/0-1.md)の計算で、途中の金額をいつ丸めるか考えてみます。

また、「[会計・法務・リスク・金融の数理と制度](finance-law-math/index.md)」でも、高次元空間への直交射影としての最小二乗法（[0-8](finance-law-math/0/0-8.md)）、2次形式とラグランジュ乗数法による最適化（[0-9](finance-law-math/0/0-9.md)・[9-5](finance-law-math/9/9-5.md)）、非負の数のペアの同値類（グロタンディーク群）として捉える複式簿記（[2-1](finance-law-math/2/2-1.md)）など、線形代数・微積分・代数構造が実務の背後でそのまま働いています。


</details>

<details markdown="1" class="desk-more">
<summary>各テーマのねらいとキーワード</summary>

### [4次元以上を見るための幾何学とトポロジー](seeing-4d/index.md)

網膜に直接映すことのできない4次元以上の空間を、「影を落とす（射影）」「輪切りにする（断面）」「対称性で分類する（鏡映群）」「中から歩く（立体射影と四元数）」「次元を上げて制約を解放する（動的トポロジー）」という5つの数理的アプローチで捉えるノートです。第0部で高次元の内積・二重回転・商位相・群作用を整備した上で、第5部の3次元球面 $S^3$ ですべての道具を統合し、第6部で高次元特有のトポロジー的自由度を扱います。

* **主なキーワード：** 二重回転 $\mathrm{SO}(4)$、射影空間 $\mathbb{RP}^n$、シュレーゲル図、離散コホモロジー $H^1$、写像の特異点、モース理論、コクセター図形と正多胞体分類、四元数 $\mathbb{H}$、ホップ・ファイブレーション、結び目の4次元解消

### [現代の会計・法務・リスク・金融を読み解くための数理と制度](finance-law-math/index.md)

確率・統計・最適化（第0部）と経済・会計・法学（第1〜3部）を共通の土台とし、税制・不動産・家族法と相続（第4〜6部）、さらに生命保険・年金数理・損害保険と危険理論・資産評価と金融工学（第7〜9部）までを順に整理するノートです。マルコフ過程・ポアソン過程・GLM・ブラウン運動と伊藤の補題の直感といった専門数理は実際に使う直前の節で導入し、各節でモデルや制度の前提が成り立たない条件と実務上・制度上の対応もあわせて検証します。

* **主なキーワード：** 時間価値とローン数理、因果推論、情報の非対称性、複式簿記と新リース会計基準、民法・倒産法・会社法・行政法、超過累進税率と年収の壁、借地借家法・養子縁組・相続税、Thiele の微分方程式、Lundberg の不等式、効率的フロンティア、ブラック＝ショールズ公式

### [現代の計算機システムを読み解くための構造と設計](cs-systems/index.md)

1行のソースコードが電気信号としてCPUやGPU上で実行され、メモリやディスクを安全に共有し、ネットワークを越えてデータベースに永続化され、クラウドインフラと分散システム上で高信頼に運用されるまでの仕組みを、第0〜1部（ハードウェア制約・GPU/SIMD・ABI・バイナリ）、第2部（コンパイラとGC）、第3〜5部（OS・並行性・I/O・保護・非同期実行）、第6〜7部（ネットワーク・待ち行列・暗号・圧縮・Web保護）、第8〜9部（関係データモデル・DBMS内部構造）、第10〜11部（仮想化・コンテナ・Webインフラ・分散システムと信頼性工学）の全12部（96節）で積み上げるノートです。階層をまたぐ共通構造（キャッシュ・間接参照・追記ログ等）と、素朴な設計が現実の制約で破綻する条件および補正の仕組みを軸に整理します。

* **主なキーワード：** 2の補数とアラインメント、5段パイプラインとキャッシュ、ELFとGOT/PLT、構文解析とレジスタ割当、多段ページテーブルとTLB、CASとメモリモデル、i-nodeとジャーナリング、TCP輻輳制御と待ち行列理論、正規化（1NF〜5NF）、$\text{B}^+$木・2PL/MVCC・WAL


</details>

個人の備忘録です。正確性・最新性・網羅性は保証していません。出典としての引用や判断の根拠としての利用はお控えください。
{ .desk-disclaimer }
