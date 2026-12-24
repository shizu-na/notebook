# 総合演習：現代の計算機システムを読み解く実務ケーススタディ（全10問）

第0部から第11部までの全96節で学んだハードウェア・バイナリ・コンパイラ・OS・並行性・ネットワーク・Web保護・データベース・仮想化・分散システムの知識を総動員し、**実務の現場で遭遇する現象・障害調査・設計判断を複数階層にまたがって読み解く**ための総合演習です。

各節末の確認問題が単元ごとの基礎を確かめる練習であるのに対し、本シリーズの全10問は、実際の技術調査メモ・ポストモーテム・アーキテクチャレビューに近い形で構成しています。まずは状況文と観測データ（プロファイラ出力・ログ・SQL・メトリクスなど）を読み、小問 `(a) → (b) → (c)` の誘導に沿って1歩ずつ原因や設計を組み立ててみてください。解答欄の末尾には **「この仕組み、現実のここでも生きている」** として、Redis・Docker・PostgreSQL・Linux カーネル・ブラウザ・vLLM・Kubernetes といった現代の具体的なソフトウェアとの繋がりも整理しているため、演習として解いたあとも**独立した技術読み物**として活用できます。

---

## 全10問と第0〜11部の横断対応マップ

<figure style="text-align: center; margin: 1.5em 0;">
<svg viewBox="0 0 640 264" width="100%" style="max-width: 640px; height: auto; font-family: system-ui, -apple-system, sans-serif;" role="img" aria-label="総合演習全10問が第0部から第11部までのどの層を縦断して結び付けるかを示す対応マップ">
  <rect x="6" y="6" width="628" height="252" rx="10" fill="rgba(99, 102, 241, 0.03)" stroke="currentColor" stroke-opacity="0.28" stroke-width="1.1"/>
  <text x="320" y="25" text-anchor="middle" font-size="11" font-weight="bold" fill="#6366f1">全10問が縦断する計算機システムの階層マップ（全12部・全96節）</text>

  <!-- Left column: 6 Layer bands -->
  <rect x="16" y="38" width="136" height="26" rx="5" fill="rgba(168, 85, 247, 0.14)" stroke="#a855f7" stroke-width="1.1"/>
  <text x="84" y="55" text-anchor="middle" font-size="8.2" font-weight="bold" fill="#a855f7">第10〜11部：仮想化・分散・SRE</text>

  <rect x="16" y="70" width="136" height="26" rx="5" fill="rgba(245, 158, 11, 0.14)" stroke="#d97706" stroke-width="1.1"/>
  <text x="84" y="87" text-anchor="middle" font-size="8.2" font-weight="bold" fill="#d97706">第8〜9部：SQL・DBMS・WAL</text>

  <rect x="16" y="102" width="136" height="26" rx="5" fill="rgba(16, 185, 129, 0.14)" stroke="#10b981" stroke-width="1.1"/>
  <text x="84" y="119" text-anchor="middle" font-size="8.2" font-weight="bold" fill="#10b981">第6〜7部：NW・圧縮・暗号・Web</text>

  <rect x="16" y="134" width="136" height="26" rx="5" fill="rgba(59, 130, 246, 0.14)" stroke="#3b82f6" stroke-width="1.1"/>
  <text x="84" y="151" text-anchor="middle" font-size="8.2" font-weight="bold" fill="#3b82f6">第3〜5部：OS・並行・FS・非同期</text>

  <rect x="16" y="166" width="136" height="26" rx="5" fill="rgba(99, 102, 241, 0.14)" stroke="#6366f1" stroke-width="1.1"/>
  <text x="84" y="183" text-anchor="middle" font-size="8.2" font-weight="bold" fill="#6366f1">第1〜2部：ABI・ELF・最適化・GC</text>

  <rect x="16" y="198" width="136" height="26" rx="5" fill="rgba(239, 68, 68, 0.14)" stroke="#ef4444" stroke-width="1.1"/>
  <text x="84" y="215" text-anchor="middle" font-size="8.2" font-weight="bold" fill="#ef4444">第0部：CPU・キャッシュ・GPU</text>

  <!-- 10 vertical columns: x = 162, step = 46, width = 40 -->
  <!-- Q1: P0, P1-2, P3-5 -->
  <rect x="162" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="182" y1="147" x2="182" y2="211" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="182" cy="147" r="5" fill="#3b82f6"/><circle cx="182" cy="179" r="5" fill="#6366f1"/><circle cx="182" cy="211" r="5" fill="#ef4444"/>
  <text x="182" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第1問</text>
  <text x="182" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">16コア</text>

  <!-- Q2: P1-2, P3-5 -->
  <rect x="208" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="228" y1="147" x2="228" y2="179" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="228" cy="147" r="5" fill="#3b82f6"/><circle cx="228" cy="179" r="5" fill="#6366f1"/>
  <text x="228" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第2問</text>
  <text x="228" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">ELF起動</text>

  <!-- Q3: P1-2, P3-5 -->
  <rect x="254" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="274" y1="147" x2="274" y2="179" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="274" cy="147" r="5" fill="#3b82f6"/><circle cx="274" cy="179" r="5" fill="#6366f1"/>
  <text x="274" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第3問</text>
  <text x="274" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">ReDoS/GC</text>

  <!-- Q4: P3-5, P10-11 -->
  <rect x="300" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="320" y1="51" x2="320" y2="147" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="320" cy="51" r="5" fill="#a855f7"/><circle cx="320" cy="147" r="5" fill="#3b82f6"/>
  <text x="320" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第4問</text>
  <text x="320" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">fork/CoW</text>

  <!-- Q5: P3-5, P8-9 -->
  <rect x="346" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="366" y1="83" x2="366" y2="147" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="366" cy="83" r="5" fill="#d97706"/><circle cx="366" cy="147" r="5" fill="#3b82f6"/>
  <text x="366" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第5問</text>
  <text x="366" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">停電回復</text>

  <!-- Q6: P3-5, P6-7, P10-11 -->
  <rect x="392" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="412" y1="51" x2="412" y2="147" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="412" cy="51" r="5" fill="#a855f7"/><circle cx="412" cy="115" r="5" fill="#10b981"/><circle cx="412" cy="147" r="5" fill="#3b82f6"/>
  <text x="412" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第6問</text>
  <text x="412" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">連鎖倒壊</text>

  <!-- Q7: P6-7, P8-9, P10-11 -->
  <rect x="438" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="458" y1="51" x2="458" y2="115" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="458" cy="51" r="5" fill="#a855f7"/><circle cx="458" cy="83" r="5" fill="#d97706"/><circle cx="458" cy="115" r="5" fill="#10b981"/>
  <text x="458" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第7問</text>
  <text x="458" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">購入決済</text>

  <!-- Q8: P0, P3-5, P6-7, P10-11 -->
  <rect x="484" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="504" y1="51" x2="504" y2="211" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="504" cy="51" r="5" fill="#a855f7"/><circle cx="504" cy="115" r="5" fill="#10b981"/><circle cx="504" cy="147" r="5" fill="#3b82f6"/><circle cx="504" cy="211" r="5" fill="#ef4444"/>
  <text x="504" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第8問</text>
  <text x="504" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">動画＆AI</text>

  <!-- Q9: P8-9, P10-11 -->
  <rect x="530" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="550" y1="51" x2="550" y2="83" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="550" cy="51" r="5" fill="#a855f7"/><circle cx="550" cy="83" r="5" fill="#d97706"/>
  <text x="550" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第9問</text>
  <text x="550" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">DB選定</text>

  <!-- Q10: P3-5, P6-7, P8-9, P10-11 -->
  <rect x="576" y="38" width="40" height="186" rx="5" fill="rgba(128,128,128,0.06)" stroke="currentColor" stroke-opacity="0.2" stroke-width="1"/>
  <line x1="596" y1="51" x2="596" y2="147" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.4"/>
  <circle cx="596" cy="51" r="5" fill="#a855f7"/><circle cx="596" cy="83" r="5" fill="#d97706"/><circle cx="596" cy="115" r="5" fill="#10b981"/><circle cx="596" cy="147" r="5" fill="#3b82f6"/>
  <text x="596" y="240" text-anchor="middle" font-size="7.6" font-weight="bold" fill="currentColor">第10問</text>
  <text x="596" y="251" text-anchor="middle" font-size="6.8" fill="currentColor" opacity="0.85">防御＆SRE</text>
</svg>
<figcaption style="font-size: 0.88em; opacity: 0.85;">図S-1：総合演習の全10問と、それぞれが縦断する計算機システムの階層</figcaption>
</figure>

---

## 全3編の目次（興味のあるテーマから読み進められます）

各問をじっくり読み込めるよう、テーマの領域ごとに 3 つの編へ分割しています。第1問から順に辿ることも、気になっている現実の仕組みから開くこともできます。

### [編1：低レイヤ・実行時・メモリと OS の深部（第1〜4問）](synthesis/part1-lowlevel-os.md)

ハードウェアの物理制約・コンパイラ最適化・ELF バイナリ・ランタイム（正規表現／GC）・OS の仮想記憶と `fork()` が絡み合う 4 つの調査ケースを扱います。

| 問題 | ケーススタディの主題 | 主に横断する節 | 繋がる現代の仕組み |
| :---: | :--- | :--- | :--- |
| **第1問** | `-O2` で止まらなくなり、16 コアの ARM サーバで逆に遅くなった集計プログラム | [0-6](0/0-6.md)・[0-13](0/0-13.md)・[2-7](2/2-7.md)・[4-3](4/4-3.md) | Linux カーネル／Go ランタイムのパディング、ARM 移行時の並列バグ |
| **第2問** | 10 MiB の配列が 16 KiB の実行ファイルに収まる理由と、起動〜初回呼び出し・メモリ保護 | [1-4](1/1-4.md)・[1-5](1/1-5.md)・[3-5](3/3-5.md)・[3-7](3/3-7.md)・[5-8](5/5-8.md) | 共有ライブラリの物理メモリ共有、V8 などブラウザ JIT と $\text{W}\oplus\text{X}$ |
| **第3問** | 入力文字列 1 つで CPU 100%・メモリ逼迫・新規接続拒否に陥った Web API | [2-2](2/2-2.md)・[2-9](2/2-9.md)・[5-2](5/5-2.md) | Cloudflare 正規表現障害と RE2（Go/Rust）、世代別 GC、`ulimit` |
| **第4問** | `fork()` で 100 GiB メモリ DB が止まらず保存できた理由と、急に遅くなった瞬間 | [3-2](3/3-2.md)・[3-5](3/3-5.md)・[3-7](3/3-7.md)・[10-2](10/10-2.md) | Redis の THP 無効化推奨、Docker コンテナの高速起動、Git・ZFS の CoW |

---

### [編2：ストレージ・Web インフラ・トランザクションの整合性（第5〜7問）](synthesis/part2-storage-web.md)

電源喪失からの復旧、アクセス集中時の連鎖障害と非同期サーバの OOM、EC サイトの購入・決済における整合性問題という、実務で頻出する 3 つのシステム障害・設計ケースを扱います。

| 問題 | ケーススタディの主題 | 主に横断する節 | 繋がる現代の仕組み |
| :---: | :--- | :--- | :--- |
| **第5問** | 電源喪失の直後にファイルも注文データも壊れなかった理由と、壊れ得る境界条件 | [5-4](5/5-4.md)・[5-6](5/5-6.md)・[8-1](8/8-1.md)・[9-1](9/9-1.md)・[9-8](9/9-8.md) | SQLite の WAL モード、PostgreSQL の `full_page_writes`、SSD の PLP |
| **第6問** | 人気記事の公開直後に起きた連鎖倒壊と、非同期 API サーバの OOM 墜落ポストモーテム | [5-10](5/5-10.md)・[7-4](7/7-4.md)・[10-2](10/10-2.md)・[10-3](10/10-3.md)・[11-4](11/11-4.md) | 指数バックオフ＋ジッタ、Nginx / Node.js / Go の非同期 I/O とバックプレッシャ |
| **第7問** | EC サイト購入ボタン 1 回の全層追跡と、タイムセール二重課金・在庫マイナス・発送漏れ | [6-8](6/6-8.md)・[7-2](7/7-2.md)・[7-7](7/7-7.md)・[9-6](9/9-6.md)・[9-7](9/9-7.md)・[10-3](10/10-3.md)・[11-3](11/11-3.md) | Stripe の `Idempotency-Key`、PostgreSQL SSI vs InnoDB、Debezium CDC＋Outbox |

---

### [編3：現代のクラウド基盤・分散システム・防御と信頼性（第8〜10問）](synthesis/part3-cloud-distributed.md)

動画配信と生成 AI（LLM）推論の物理制約、大規模データ基盤の選定と分散合意、リリース前セキュリティ監査と SRE の信頼性運用という、現代クラウド基盤の中核となる 3 つのレビューケースを扱います。

| 問題 | ケーススタディの主題 | 主に横断する節 | 繋がる現代の仕組み |
| :---: | :--- | :--- | :--- |
| **第8問** | なぜ大規模動画配信と生成 AI 推論は真逆の物理制約にぶつかるのか | [0-14](0/0-14.md)・[3-4](3/3-4.md)・[3-5](3/3-5.md)・[7-9](7/7-9.md)・[10-3](10/10-3.md) | YouTube / Netflix の DSR 配信、LLM の TTFT vs TPOT、vLLM の PagedAttention |
| **第9問** | 3 業務のデータ基盤選定と、ネットワーク分断・ノード増設時の設計判断レビュー | [7-8](7/7-8.md)・[8-7](8/8-7.md)・[9-2](9/9-2.md)・[9-9](9/9-9.md)・[11-2](11/11-2.md)・[11-3](11/11-3.md) | PostgreSQL・RocksDB・DuckDB/Parquet の棲み分け、`etcd` の Raft、Dynamo のハッシュリング |
| **第10問** | 本番リリース前のセキュリティ監査＆信頼性（SRE）レビュー | [5-7](5/5-7.md)・[5-8](5/5-8.md)・[7-11](7/7-11.md)・[8-6](8/8-6.md)・[10-2](10/10-2.md)・[11-4](11/11-4.md) | ブラウザの SOP サンドボックス、gVisor / Firecracker 隔離、Google SRE・OpenTelemetry |

---

* [計算機システムのトップ目次へ戻る](index.md)
* [第11部 最終節（11-4. 信頼性工学・オブザーバビリティと全12部の総括）へ戻る](11/11-4.md)
