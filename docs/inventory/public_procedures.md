# 開発手順の棚卸しと反映の確認

2026年12月17日 ｜ 公開14リポジトリの47項目 ｜ レビュー用

[反映状況の点検](#反映状況の点検) ・ [分類別索引](#分類別索引) ・ [草案を読むときの注意](#草案を読むときの注意)

[棚卸しの基準](../NEXT.md) に沿い、公開された資料で確認できる開発手順をまとめた。リンクは調査した版を指す。分類と「次」は評価案。実施の可否は対象ごとの権限、依頼と現行の手順で判断する。手順の採用、配備、他のリポジトリへの一括適用はこの台帳の対象外。

## 反映状況の点検

会話や引き継ぎに残った作業を再開するときの確認例。既にある仕事の記録に必要な情報だけ補う。

1. [目的](#成果と判断条件を固定する) と [範囲](#要件と保護範囲を書き分ける) を確認する。決定、比較中の案、取り下げた案、今回の依頼を区別する。比較だけの依頼なら比較で終える。
2. [現行版と未統合の差分](#未統合の作業を拾う) を確認する。対象パス、既定ブランチ、関連PRの変更内容を照合し、同じ修正があればその証拠を残す。手元のパッチは基準版と照合する。
3. [公開範囲](#何を外に出せるか切り分ける) と変更の許可を確認する。公開リポジトリでは作業ブランチやPRも閲覧可能になる。会話本文や内部資料を転記しない。
4. 必要な差分を許可された範囲で作り、[同じ条件で検証](#修正前後の証拠を照合する) する。成果物に応じて [PRレビューの確認例](../checklists/pr_review_checklist.md) を使う。反映の依頼があれば作業ブランチに送り、リモートのコミットと変更内容を再取得して検証した版と照合する。応答が不明なら到達状況を確認してから再試行する。
5. [審査・統合・稼働](#審査と統合と実運用を分ける) のどこまで確認できたか記録する。残件には理由、再開条件、次に開くパスを付ける。反映不要のときは変更を増やさない。

| 手元の情報 | 確認する証拠 | 記録の例 |
|---|---|---|
| ZIPと試験記録がある | 対応するファイルの内容と対象コミット | 作成済み。リモート未確認 |
| pushの応答が途切れた | リモートの枝、対象パスと差分、同じ目的のPR | 到達不明。再送前に照合 |
| PR画面で検査が成功 | 最新のhead、検査対象の版、base、マージ記録 | PR検証済み。統合待ち |
| 過去に未送信と報告された | 既定ブランチにある修正と履歴 | 既に反映済み。再適用不要 |
| 本番確認の依頼もある | 配備記録と対象環境での再現結果 | 統合済み。対象環境は未確認 |

## 分類別索引

同じ資料でも責任範囲やリスクが異なる手順を分けた。番号は項目の識別用で欠番がある。実装依存の高低は転用時に必要な調整量を表す。復旧欄には評価の取り消しと実作業の復帰を区別して記す。

**READY 22件**　記載した範囲で参照できる

[P01](#既存手順を分類する) ・ [P02](#文書だけで役割を復元する) ・ [P04](#責任の境界を先に分ける) ・ [P07](#未統合の作業を拾う) ・ [U01](#成果と判断条件を固定する) ・ [U02](#必要性と再利用を確かめる) ・ [U03](#検証者の独立性を確認する) ・ [U04](#修正前後の証拠を照合する) ・ [U05](#何を外に出せるか切り分ける) ・ [U06](#失敗記録と復旧条件を引き継ぐ) ・ [S01](#要件と保護範囲を書き分ける) ・ [S02](#依存順に作業を分ける) ・ [S03](#新機能の変更を最小にする) ・ [S04](#再現した不具合を一つずつ切り分ける) ・ [S05](#整理の前後で挙動を比較する) ・ [S06](#検証済みと推定を分ける) ・ [S08](#既存の手順に足りない項目を探す) ・ [V02](#審査と統合と実運用を分ける) ・ [V03](#合格条件を成果物の版に結びつける) ・ [V08](#配布物そのものを検証する) ・ [V09](#再試行と衝突時の不変条件を確かめる) ・ [L02](#実装の主張を一次資料へ戻す)

**DRAFT 9件**　提案・検証待ち

[H02](#作業契約の六項目を確認する) ・ [V04](#引継ぎと判断の版を照合する) ・ [K01](#同名の草案と現行の棚卸しを分ける) ・ [K02](#作業量と中止条件を点検する) ・ [K03](#作業の再開に必要な情報を照合する) ・ [K04](#試験番号と完了条件を突き合わせる) ・ [K05](#承認の対象と範囲を照合する) ・ [K06](#接続先ごとの制約を確認する) ・ [K07](#交代前後で条件が変わらないか見る)

**STALE 2件**　過去の解釈だけを保留

[V06](#旧コマンドの検証対象を読み替える) ・ [R02](#旧記録の権限解釈を退ける)

**DUPLICATE 2件**　共通点と併存理由を点検

[P05](#同じ点検欄を照合する) ・ [P06](#同期が必要な指示書を見分ける)

**RISKY 6件**　外部への影響を審査するまで実行を保留

[S09](#手動反映とプルリクエストの条件を照合する) ・ [V05](#中断時の二重実行を見分ける) ・ [L05](#依頼の受付と書込承認の差を調べる) ・ [K08](#正本の保護条件を確認する) ・ [K09](#展開前提を審査対象に留める) ・ [K10](#外部処理の承認案を対照する)

**MOVE 4件**　詳細は対象側の所管。移動は行わない

[S07](#レビュー用プロンプトの違いを残す) ・ [V01](#完了報告と原証拠を突き合わせる) ・ [L04](#動画の完了報告を検査項目に戻す) ・ [K11](#個人メモと公開用の提案を区別する)

**ARCHIVE 2件**　当時の経緯に限定

[R01](#旧開発の復帰単位を読み取る) ・ [R03](#初回の試験記録を保存する)

## 草案を読むときの注意

- [PR #1](https://github.com/nobutakayamauchi/rts-dev-protocol/pull/1) は統合済み。[PR #2](https://github.com/nobutakayamauchi/rts-dev-protocol/pull/2) と [PR #3](https://github.com/nobutakayamauchi/rts-dev-protocol/pull/3) は調査時点で未統合。#2 の `docs/inventory/dev_protocol_inventory.md` は開発基盤の案を13件扱う。独立した棚卸しが上書きしないよう、本資料は別名で置く。
- 旧版 `36eb72d` の[試験票](#試験番号と完了条件を突き合わせる)は互換試験が5件で、C03・C04・C05 の意味が後の草案と異なる。[移行方針の再確認](#交代前後で条件が変わらないか見る)を参照し、番号だけで合格を転記しない。
- [リポジトリの境界](../STATUS.md) と [作業上の注意](../../AGENTS.md) を優先する。外部操作、実行時の権限や費用、復帰手順の有効性は文書の照合だけでは確定できない。

## 調査と分類

[P01 既存手順を分類する](#既存手順を分類する) ・ [P02 文書だけで役割を復元する](#文書だけで役割を復元する) ・ [P04 責任の境界を先に分ける](#責任の境界を先に分ける) ・ [P05 同じ点検欄を照合する](#同じ点検欄を照合する) ・ [P06 同期が必要な指示書を見分ける](#同期が必要な指示書を見分ける) ・ [P07 未統合の作業を拾う](#未統合の作業を拾う)

### 既存手順を分類する

**P01**　`READY`　横断・文書棚卸し　｜　実装依存 **低**

- **入出力**　手順・指示文・点検表・現状資料 → 名称、所在、目的、適用先、入出力、危険と次の一手を含む台帳
- **禁止・危険**　分類だけでファイルを移さない。外部作用や一括変更を見落とすと、調査が実行指示になる
- **レビュー**　全体への適用には別の判断が必要。危険な項目は展開せず審査待ち
- **復旧**　案の撤回のみ
- **次**　承認・復旧の記載がそろわない H02 を原文と再照合する

**根拠**　現行資料

- rts-dev-protocol/docs/NEXT.md　[7–13行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/docs/NEXT.md#L7-L13)・[24–51行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/docs/NEXT.md#L24-L51)・[65–79行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/docs/NEXT.md#L65-L79)
- rts-dev-protocol/AGENTS.md　[27–45行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/AGENTS.md#L27-L45)

### 文書だけで役割を復元する

**P02**　`READY`　rts-dev-protocol・資料整備　｜　実装依存 **低**

- **入出力**　README、STATUS、NEXT と隣接先の責任 → 役割・境界・次工程・参照切れ・変更有無の記録
- **禁止・危険**　製品、実行環境、営業手順、秘密、RTSの正本データを取り込まない。責任の二重化を防ぐ
- **レビュー**　資料の整合と実装影響の有無を確認
- **復旧**　原典は維持し判定だけ差し戻す
- **次**　次工程の成果物パスを各版で照合する

**根拠**　現行資料

- rts-dev-protocol/README.md　[19–44行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/README.md#L19-L44)
- rts-dev-protocol/docs/STATUS.md　[45–73行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/docs/STATUS.md#L45-L73)
- rts-dev-protocol/AGENTS.md　[7–25行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/AGENTS.md#L7-L25)・[42–45行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/AGENTS.md#L42-L45)

### 責任の境界を先に分ける

**P04**　`READY`　横断・既存システムの整理　｜　実装依存 **低**

- **入出力**　現状・担当範囲・関連ファイル → 本体、提供元依存、共用、不明の分離案と根拠
- **禁止・危険**　整理中に移動・削除・依存追加をしない。読み取り点検へ書換えを伴う整形を混ぜない
- **レビュー**　不明・指示衝突は保留し担当者へ
- **復旧**　提案を破棄、原配置を維持
- **次**　不明な1件の担当根拠だけ追う

**根拠**　現行資料

- RTS-AGE/docs/NEXT.md　[9–48行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/docs/NEXT.md#L9-L48)・[73–95行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/docs/NEXT.md#L73-L95)
- RTS-AGE/AGENTS.md　[36–77行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/AGENTS.md#L36-L77)
- RTS-AGE/ASTRA_ONE_SHEET.md　[7–14行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/ASTRA_ONE_SHEET.md#L7-L14)

### 同じ点検欄を照合する

**P05**　`DUPLICATE`　個別・信号資料とスキル定義　｜　実装依存 **低**

- **入出力**　各 NEXT の品目、用途、状態、残件 → [P01](#既存手順を分類する) と共通の欄、固有の出所・経路・定義欄の対応
- **禁止・危険**　ラベルの意味を一括置換しない。信号資料のREADYは開発手順の採用判断に使えない
- **レビュー**　各資料の適用範囲を確認
- **復旧**　原分類を残す
- **次**　1件の出所欄と禁止事項を残せるか見る

**根拠**　重複元

- RTS-Signal-Feeds/docs/NEXT.md　[3–13行](https://github.com/nobutakayamauchi/RTS-Signal-Feeds/blob/8cc011416c52608356b55e0e310c6c05a5db2ee9/docs/NEXT.md#L3-L13)・[23–52行](https://github.com/nobutakayamauchi/RTS-Signal-Feeds/blob/8cc011416c52608356b55e0e310c6c05a5db2ee9/docs/NEXT.md#L23-L52)
- RTS-Signal-Feeds/docs/STATUS.md　[18–41行](https://github.com/nobutakayamauchi/RTS-Signal-Feeds/blob/8cc011416c52608356b55e0e310c6c05a5db2ee9/docs/STATUS.md#L18-L41)
- RTS-Skills-/docs/NEXT.md　[22–43行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/docs/NEXT.md#L22-L43)

### 同期が必要な指示書を見分ける

**P06**　`DUPLICATE`　個別・複数のAI向け指示　｜　実装依存 **中**

- **入出力**　2つの入口ファイルと同期指定 → 指示の同一性と相違箇所の記録
- **禁止・危険**　重複だけで片方を削らない。片側だけの更新は利用環境で指示を分岐させる
- **レビュー**　RTS-AGE は両者同文を明記。取得版では同じblob
- **復旧**　同期案の撤回のみ
- **次**　次に版が変わった時点で同一性を再確認

**根拠**　重複元

- RTS-AGE/AGENTS.md　[1–11行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/AGENTS.md#L1-L11)
- RTS-AGE/CLAUDE.md　[1–11行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/CLAUDE.md#L1-L11)・[36–55行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/CLAUDE.md#L36-L55)

### 未統合の作業を拾う

**P07**　`READY`　横断・再実装前の調査　｜　実装依存 **低**

- **入出力**　対象課題、main、未統合PR、枝、旧資料 → 継続審査・修復・置換済み・実験保存・陳腐化の候補と不足証拠
- **禁止・危険**　一覧上の緑やopenを統合済みと読まない。旧枝の一括取込やPRの自動終了は範囲外
- **レビュー**　現行の責任者と必要な根拠を照合
- **復旧**　候補を保留に戻す
- **次**　同じパスを main とPR先端の双方で引く

**根拠**　現行資料

- RTS-Evolution/docs/ECOSYSTEM_REASSEMBLY_INVENTORY_2026-09-05.md　[97–147行](https://github.com/nobutakayamauchi/RTS-Evolution/blob/79b023ffe194659927fe5045bef7e881aaf62be5/docs/ECOSYSTEM_REASSEMBLY_INVENTORY_2026-09-05.md#L97-L147)
- RTS-Evolution/contracts/INTEROP_CONTRACT_V1.md　[298–309行](https://github.com/nobutakayamauchi/RTS-Evolution/blob/79b023ffe194659927fe5045bef7e881aaf62be5/contracts/INTEROP_CONTRACT_V1.md#L298-L309)
- RTS-Evolution/AGENTS.md　[6–25行](https://github.com/nobutakayamauchi/RTS-Evolution/blob/79b023ffe194659927fe5045bef7e881aaf62be5/AGENTS.md#L6-L25)

[分類別索引に戻る](#分類別索引)

## 目的と判断

[U01 成果と判断条件を固定する](#成果と判断条件を固定する) ・ [U02 必要性と再利用を確かめる](#必要性と再利用を確かめる) ・ [U03 検証者の独立性を確認する](#検証者の独立性を確認する) ・ [U04 修正前後の証拠を照合する](#修正前後の証拠を照合する) ・ [U05 何を外に出せるか切り分ける](#何を外に出せるか切り分ける) ・ [U06 失敗記録と復旧条件を引き継ぐ](#失敗記録と復旧条件を引き継ぐ)

### 成果と判断条件を固定する

**U01**　`READY`　横断・判断の準備　｜　実装依存 **低**

- **入出力**　依頼、守る成果、対象外、権限・費用・時間、合格証拠 → 比較に使う条件の短い記録
- **禁止・危険**　根拠のない要件追加や途中の目標変更を避ける。目標を動かすと同じ条件で評価できない
- **レビュー**　不明な前提と人の判断が必要な点を区分
- **復旧**　元の依頼に戻り条件を再照合
- **次**　既存ケースの成功条件が観測できる表現か確認

**根拠**　現行資料

- Ultimate-Loop/METHOD.md　[27–56行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/METHOD.md#L27-L56)
- Ultimate-Loop/.agents/skills/ultimate-loop/SKILL.md　[16–35行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/.agents/skills/ultimate-loop/SKILL.md#L16-L35)

### 必要性と再利用を確かめる

**U02**　`READY`　横断・着手判断　｜　実装依存 **低**

- **入出力**　[U01](#成果と判断条件を固定する) の条件、現状、既存手段、外部候補 → 不要・既存利用・組合せ・限定手作業・最小補完・新規試作の判断理由
- **禁止・危険**　安全・証拠・復旧の条件を落として単純案を勝たせない。新しさや試作許可を採用根拠にしない
- **レビュー**　優位を主張する場合は最新根拠と同条件での比較を確認
- **復旧**　既存手段の継続も候補に残す
- **次**　新規案にしか満たせない要件を1つ原資料で確認

**根拠**　現行資料

- Ultimate-Loop/METHOD.md　[89–103行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/METHOD.md#L89-L103)・[146–209行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/METHOD.md#L146-L209)

### 検証者の独立性を確認する

**U03**　`READY`　横断・独立レビュー　｜　実装依存 **中**

- **入出力**　対象版、開始・終了時の差分、技術的な書込制約 → 独立性の根拠または未確認の理由
- **禁止・危険**　検証者は対象を修正しない。指示文や前後差分ゼロだけで書込不能とは言えない
- **レビュー**　重大判断では並行変更の有無と制約を別に確認
- **復旧**　汚染された判定を無効化し別版で再評価
- **次**　既存報告に書込制約の証跡があるか確認

**根拠**　現行資料

- Ultimate-Loop/AGENTS.md　[43–59行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/AGENTS.md#L43-L59)・[74–86行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/AGENTS.md#L74-L86)

### 修正前後の証拠を照合する

**U04**　`READY`　横断・障害記録の査読　｜　実装依存 **低**

- **入出力**　変更前後の識別子、期待値、実測、再現と回帰の記録 → 修正確認済み／不足証拠
- **禁止・危険**　ビルド成功だけでは動作確認にならない。別の環境や版の証跡を混ぜない
- **レビュー**　同じ失敗条件の再確認と時系列を照合。配備のない成果物は相当する確認境界を使う
- **復旧**　証拠不足なら判定を分析中に戻す。実機復元は個別
- **次**　1件の元の失敗と修正後の同一条件を対にする

**根拠**　現行資料

- Ultimate-Loop/METHOD.md　[56行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/METHOD.md#L56)・[287–320行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/METHOD.md#L287-L320)

### 何を外に出せるか切り分ける

**U05**　`READY`　横断・公開前審査　｜　実装依存 **低**

- **入出力**　対象、現在の公開状態、権利、再現・漏えいリスク、既公開履歴 → 公開・分離・非公開の判断材料
- **禁止・危険**　警告や推奨で公開設定を変更しない。一度見えた内容は非公開化だけで回収できない
- **レビュー**　公開範囲・ライセンス変更は人が別途決定
- **復旧**　判断案は撤回可。既公開コピーは要個別確認
- **次**　私有資料を含む1件の外部提供可否を確認待ちに分ける

**根拠**　現行資料

- Ultimate-Loop/EXPOSURE_GATE.md　[89–120行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/EXPOSURE_GATE.md#L89-L120)・[140–168行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/EXPOSURE_GATE.md#L140-L168)

### 失敗記録と復旧条件を引き継ぐ

**U06**　`READY`　横断・置換と復旧　｜　実装依存 **低**

- **入出力**　旧版の要件、失敗、未解決点、権限、復旧経路 → 継続・置換の比較と引継ぎ不足一覧
- **禁止・危険**　一度の勝利や緊急復旧を恒久採用にしない。旧版の失敗を消すと同じ問題が戻る
- **レビュー**　優位の立証と権限・継続性の移管完了を分ける
- **復旧**　最低限の復元を優先し、省略した調査を記録
- **次**　引継ぎ記録から復旧先と未解決点を1件ずつ探す

**根拠**　現行資料

- Ultimate-Loop/METHOD.md　[378–421行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/METHOD.md#L378-L421)
- Ultimate-Loop/SUPERSESSION_RULE.md　[15–31行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/SUPERSESSION_RULE.md#L15-L31)・[53–75行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/SUPERSESSION_RULE.md#L53-L75)

[分類別索引に戻る](#分類別索引)

## 実装とレビュー

[S01 要件と保護範囲を書き分ける](#要件と保護範囲を書き分ける) ・ [S02 依存順に作業を分ける](#依存順に作業を分ける) ・ [S03 新機能の変更を最小にする](#新機能の変更を最小にする) ・ [S04 再現した不具合を一つずつ切り分ける](#再現した不具合を一つずつ切り分ける) ・ [S05 整理の前後で挙動を比較する](#整理の前後で挙動を比較する) ・ [S06 検証済みと推定を分ける](#検証済みと推定を分ける) ・ [S07 レビュー用プロンプトの違いを残す](#レビュー用プロンプトの違いを残す) ・ [S08 既存の手順に足りない項目を探す](#既存の手順に足りない項目を探す) ・ [S09 手動反映とプルリクエストの条件を照合する](#手動反映とプルリクエストの条件を照合する)

### 要件と保護範囲を書き分ける

**S01**　`READY`　横断・要件整理　｜　実装依存 **低**

- **入出力**　依頼、制約、対象候補、除外範囲 → 目的、受入条件、変更可否、仮定、判断待ち
- **禁止・危険**　不足要件を推測で埋めない。ついでの整理は保護対象を壊し得る
- **レビュー**　検証可能性と範囲衝突時の相談先を確認
- **復旧**　承認前の要件案を破棄
- **次**　不明な点を仮定と着手を妨げる点に分ける

**根拠**　現行資料

- RTS-Skills-/rts-skills/core/requirement-clarifier/SKILL.md　[11–42行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/requirement-clarifier/SKILL.md#L11-L42)
- RTS-Skills-/rts-skills/core/scope-locker/SKILL.md　[11–38行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/scope-locker/SKILL.md#L11-L38)

### 依存順に作業を分ける

**S02**　`READY`　横断・複数工程　｜　実装依存 **低**

- **入出力**　合意済み要件、制約、先行条件 → 作業順、並行可能部分、各工程の開始・終了条件
- **禁止・危険**　計画と実行を一緒に扱わない。同じ状態を同時編集すると結果の帰属が曖昧になる
- **レビュー**　依存関係と代替順を確認
- **復旧**　依存が曖昧なら直列の計画へ差し戻す
- **次**　先行作業が失敗した場合の後続1件を確認

**根拠**　現行資料

- RTS-Skills-/rts-skills/core/task-decomposer/SKILL.md　[11–38行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/task-decomposer/SKILL.md#L11-L38)
- Ultimate-Loop/.agents/skills/ultimate-loop/SKILL.md　[65–78行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/.agents/skills/ultimate-loop/SKILL.md#L65-L78)

### 新機能の変更を最小にする

**S03**　`READY`　横断・承認済みの局所変更　｜　実装依存 **低**

- **入出力**　要件、順序、保護範囲、対象ファイル → 最小差分の説明、確認事項、未確認点、引継ぎ
- **禁止・危険**　無関係な変更・新しい構造の先取りを避ける。緊急修理に機能追加の工程を持ち込まない
- **レビュー**　対象内で結果を検証し変更理由を追えるか確認
- **復旧**　戻せる単位と復帰点を引き継ぐ
- **次**　例の差分が合格条件のどれに対応するか調べる

**根拠**　現行資料

- RTS-Skills-/rts-skills/bundles/feature-build.md　[14–32行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/bundles/feature-build.md#L14-L32)
- RTS-Skills-/rts-skills/core/safe-implementer/SKILL.md　[11–39行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/safe-implementer/SKILL.md#L11-L39)

### 再現した不具合を一つずつ切り分ける

**S04**　`READY`　横断・不具合修理　｜　実装依存 **低**

- **入出力**　失敗状況、再現環境、ログ → 再現手順、原因候補、単一修正の検証結果と回帰記録
- **禁止・危険**　複数の修理をまとめない。原因を特定できないまま直ったと記録しない
- **レビュー**　元の失敗が消えた根拠と残る仮説を確認
- **復旧**　[S03](#新機能の変更を最小にする) の復帰点を参照。個別の戻し方は未記載
- **次**　不具合1件に再現手順と期待結果が揃うか照合

**根拠**　現行資料

- RTS-Skills-/rts-skills/bundles/bugfix.md　[14–32行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/bundles/bugfix.md#L14-L32)
- RTS-Skills-/rts-skills/core/systematic-debugger/SKILL.md　[11–40行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/systematic-debugger/SKILL.md#L11-L40)

### 整理の前後で挙動を比較する

**S05**　`READY`　横断・挙動を保つ整理　｜　実装依存 **低**

- **入出力**　整理対象、変えない挙動、対象外、作業順 → 可逆な変更単位、挙動の確認結果と残件
- **禁止・危険**　機能追加・不具合修理と混在させない。挙動差の原因を特定できなくなる
- **レビュー**　範囲固定後に分解し保護対象を検証
- **復旧**　変更単位ごとの復帰点を参照。個別手段は未記載
- **次**　前後で不変にすべき挙動を1つ対応付ける

**根拠**　現行資料

- RTS-Skills-/rts-skills/bundles/refactor.md　[14–32行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/bundles/refactor.md#L14-L32)
- RTS-Skills-/rts-skills/core/safe-implementer/SKILL.md　[29–39行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/safe-implementer/SKILL.md#L29-L39)

### 検証済みと推定を分ける

**S06**　`READY`　横断・検証と変更報告　｜　実装依存 **低**

- **入出力**　期待値、実施方法、実測、差分 → 検証済み・未検証・仮定、理由、影響、残る危険と次の確認
- **禁止・危険**　未実行や失敗を除かない。検証範囲以上の完了報告につながる
- **レビュー**　主張ごとに確認手段と結果を突き合わせる
- **復旧**　根拠のない判定を未検証に戻す
- **次**　1つの成功主張から元の確認記録まで遡る

**根拠**　現行資料

- RTS-Skills-/rts-skills/core/verification-runner/SKILL.md　[11–41行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/verification-runner/SKILL.md#L11-L41)
- RTS-Skills-/rts-skills/core/change-recorder/SKILL.md　[11–38行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/change-recorder/SKILL.md#L11-L38)

### レビュー用プロンプトの違いを残す

**S07**　`MOVE`　個別・AI別のレビュー指示　｜　実装依存 **中**

- **入出力**　変更と検証の記録 → Codexは範囲・正しさ・可逆性、Claudeは事実と解釈・不足と優先順を示す報告
- **禁止・危険**　書式の違いを品質の差と扱わない。どちらも未実施の検査を合格にできない
- **レビュー**　共通の事実と各環境の表現を確認
- **復旧**　出力の再作成のみ
- **次**　同じ未実施項目を両方の欄で追う

**根拠**　現行資料

- RTS-Skills-/rts-skills/README.md　[19–37行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/README.md#L19-L37)
- RTS-Skills-/rts-skills/shells/codex/review-shell.md　[6–19行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/shells/codex/review-shell.md#L6-L19)
- RTS-Skills-/rts-skills/shells/claude/review-shell.md　[6–19行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/shells/claude/review-shell.md#L6-L19)

### 既存の手順に足りない項目を探す

**S08**　`READY`　横断・繰り返す手順の記録　｜　実装依存 **低**

- **入出力**　目的、対象者、既知の失敗例 → 入力、手順、出力、検証、禁止、停止、引継ぎの不足一覧
- **禁止・危険**　特定製品の前提を共通定義に混ぜない。似た手順の増殖に注意
- **レビュー**　不明点が利用を妨げないか確認。正式採用は別判断
- **復旧**　定義案を保留
- **次**　既存手順1つの停止条件を探す

**根拠**　現行資料

- RTS-Skills-/rts-skills/core/skill-builder/SKILL.md　[11–40行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/core/skill-builder/SKILL.md#L11-L40)
- RTS-Skills-/AGENTS.md　[27–34行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/AGENTS.md#L27-L34)

### 手動反映とプルリクエストの条件を照合する

**S09**　`RISKY`　個別・公開Skillsの反映方法　｜　実装依存 **中**

- **入出力**　差分の大きさ、対象数、検証と引継ぎ → 1ファイルの軽微な修正と新規・複数ファイルの経路区分案
- **禁止・危険**　手動でmainを置換する記述を無断適用しない。版のずれで他人の差分を失う
- **レビュー**　新規はPR優先という当該文書の条件と、案件ごとの書き込み権限を区別
- **復旧**　競合時の代替経路はあるが反映済み変更の復旧手順は未記載
- **次**　新規文書の追加例でPRが必要かを確認

**根拠**　現行資料

- RTS-Skills-/docs/DEVELOPMENT_REFLECTION_POLICY.md　[10–63行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/docs/DEVELOPMENT_REFLECTION_POLICY.md#L10-L63)・[71–117行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/docs/DEVELOPMENT_REFLECTION_POLICY.md#L71-L117)・[144–165行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/docs/DEVELOPMENT_REFLECTION_POLICY.md#L144-L165)

[分類別索引に戻る](#分類別索引)

## 依頼時の確認

[H02 作業契約の六項目を確認する](#作業契約の六項目を確認する)

### 作業契約の六項目を確認する

**H02**　`DRAFT`　横断候補・実装前の依頼　｜　実装依存 **低**

- **入出力**　対象・非対象ファイル、許可・禁止変更、検証手段、停止条件 → 依頼前の不足欄
- **禁止・危険**　候補パスを作成済みの契約と誤認しない。対象外への作業拡大に注意
- **レビュー**　範囲不明や必須検証不可で停止
- **復旧**　六項目に復旧欄なし
- **次**　依頼例に不足する停止条件を1つ特定する

**根拠**　現行資料

- RTS-AGE/docs/NEXT.md　[56–71行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/docs/NEXT.md#L56-L71)
- RTS-AGE/AGENTS.md　[57–77行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6ffe689f2f1b45ee1a120b4c3d4b642485fc17d/AGENTS.md#L57-L77)
- rts-dev-protocol/docs/NEXT.md　[15–22行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/docs/NEXT.md#L15-L22)

[分類別索引に戻る](#分類別索引)

## 受入と証拠

[V01 完了報告と原証拠を突き合わせる](#完了報告と原証拠を突き合わせる) ・ [V02 審査と統合と実運用を分ける](#審査と統合と実運用を分ける) ・ [V03 合格条件を成果物の版に結びつける](#合格条件を成果物の版に結びつける) ・ [V04 引継ぎと判断の版を照合する](#引継ぎと判断の版を照合する) ・ [V05 中断時の二重実行を見分ける](#中断時の二重実行を見分ける) ・ [V06 旧コマンドの検証対象を読み替える](#旧コマンドの検証対象を読み替える) ・ [V08 配布物そのものを検証する](#配布物そのものを検証する) ・ [V09 再試行と衝突時の不変条件を確かめる](#再試行と衝突時の不変条件を確かめる)

### 完了報告と原証拠を突き合わせる

**V01**　`MOVE`　個別・TRACEの完了記録　｜　実装依存 **中**

- **入出力**　開始版、結果版、変更、テスト、保留 → 実行単位の結果報告と矛盾の有無
- **禁止・危険**　報告のPASSだけで完了を確定しない。別の作業の最新結果を取り違えない
- **レビュー**　報告欠落は未確認、差分・テストと不一致なら矛盾を維持
- **復旧**　観測と解釈を分け誤った解釈を撤回
- **次**　対象作業と版を1組対応付ける

**根拠**　現行資料

- TRACE/COMPLETION_PROTOCOL.md　[5–34行](https://github.com/nobutakayamauchi/TRACE/blob/637b39f319a142ebcf204e759a59c70cc597ae9c/COMPLETION_PROTOCOL.md#L5-L34)・[36–52行](https://github.com/nobutakayamauchi/TRACE/blob/637b39f319a142ebcf204e759a59c70cc597ae9c/COMPLETION_PROTOCOL.md#L36-L52)
- TRACE/AGENTS.md　[13–28行](https://github.com/nobutakayamauchi/TRACE/blob/637b39f319a142ebcf204e759a59c70cc597ae9c/AGENTS.md#L13-L28)

### 審査と統合と実運用を分ける

**V02**　`READY`　横断・PRの証拠確認　｜　実装依存 **低**

- **入出力**　PR番号、観測時点、base、head、Draft、マージ記録 → 審査・統合・反映・実機確認の別々の状態
- **禁止・危険**　closedやマージ用SHA単独から統合を断定しない。別の対象枝や古い観測に注意
- **レビュー**　各段階を元の記録で確認。不足は不明
- **復旧**　古い判定を時点付き記録に戻す
- **次**　PR #1 と #2 を同じ欄で比較

**根拠**　現行資料

- TRACE/PR_LIFECYCLE_EVIDENCE_V0.md　[3–21行](https://github.com/nobutakayamauchi/TRACE/blob/637b39f319a142ebcf204e759a59c70cc597ae9c/PR_LIFECYCLE_EVIDENCE_V0.md#L3-L21)・[43–53行](https://github.com/nobutakayamauchi/TRACE/blob/637b39f319a142ebcf204e759a59c70cc597ae9c/PR_LIFECYCLE_EVIDENCE_V0.md#L43-L53)
- Ultimate-Loop/AGENTS.md　[74–86行](https://github.com/nobutakayamauchi/Ultimate-Loop/blob/7fcd67fda256ad0244d1a60ddfef06ac37f06699/AGENTS.md#L74-L86)

### 合格条件を成果物の版に結びつける

**V03**　`READY`　横断・受入基準がある成果物　｜　実装依存 **中**

- **入出力**　事前の必須条件、候補版、作業者が変更できない検査と結果 → 条件ごとの合否と該当版
- **禁止・危険**　自己申告や確信度で失敗を上書きしない。構造の合格から内容の真偽・品質・公開可否を推定しない
- **レビュー**　全必須項目の合格と版の一致を照合
- **復旧**　候補変更後の旧判定は失効。元プロジェクトへの自動適用なし
- **次**　変更済み候補に以前の合格が転記されていないか確認

**根拠**　現行資料

- vector-cannon/docs/OUTCOME_CONTROL_V1.md　[32–41行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/OUTCOME_CONTROL_V1.md#L32-L41)・[65–73行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/OUTCOME_CONTROL_V1.md#L65-L73)
- vector-cannon/README.md　[102–114行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/README.md#L102-L114)

### 引継ぎと判断の版を照合する

**V04**　`DRAFT`　個別・監督用プロンプト　｜　実装依存 **高**

- **入出力**　直近の引継ぎ、証拠の識別値、残る意味判断 → 受入・限定修理・本人確認の判断案
- **禁止・危険**　失敗や不明を覆さない。予算・テスト・権限の変更は禁止。識別値だけで本人性は示せない
- **レビュー**　判断不能は人へ。実環境での引継ぎは別検証
- **復旧**　古い組合せを棄却し最新状態を確認
- **次**　架空の版ずれを1件、拒否条件に照らす

**根拠**　現行資料

- vector-cannon/docs/DOT_SUPERVISOR.md　[25–51行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/DOT_SUPERVISOR.md#L25-L51)・[103–111行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/DOT_SUPERVISOR.md#L103-L111)
- vector-cannon/docs/OUTCOME_CONTROL_V1.md　[19–23行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/OUTCOME_CONTROL_V1.md#L19-L23)・[108–121行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/OUTCOME_CONTROL_V1.md#L108-L121)

### 中断時の二重実行を見分ける

**V05**　`RISKY`　個別・外部評価の再開　｜　実装依存 **高**

- **入出力**　処理状態、予約、費用観測、上限 → 再開判断に必要な不足情報
- **禁止・危険**　処理中に中断した外部操作を盲目的に再送しない。予約は請求上限を保証しない
- **レビュー**　結果不明なら本人確認。支出と権限の確認なしに継続しない
- **復旧**　既課金は取り消せない。中断状態を維持
- **次**　予約と実測が分かれているか既存仕様で照合

**根拠**　現行資料

- vector-cannon/docs/OUTCOME_CONTROL_V1.md　[75–93行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/OUTCOME_CONTROL_V1.md#L75-L93)
- vector-cannon/README.md　[110–116行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/README.md#L110-L116)

### 旧コマンドの検証対象を読み替える

**V06**　`STALE`　個別・旧評価経路　｜　実装依存 **高**

- **入出力**　旧経路名、互換説明、評価器の記録 → 使用した評価方式の特定または未確認
- **禁止・危険**　旧 mission の結果を実Jevの証明にしない。旧機能が消えたとも言えない
- **レビュー**　評価器と証拠の生成元を確認
- **復旧**　誤った帰属だけ取り下げ、元の結果を保持
- **次**　過去の記録で経路名の有無を見る

**根拠**　履歴と照合先

- vector-cannon/README.md　[118–122行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/README.md#L118-L122)
- vector-cannon/docs/OUTCOME_CONTROL_V1.md　[43–46行](https://github.com/nobutakayamauchi/vector-cannon/blob/b01c08162d5fd88775fc9adb718a0b1677dcf7f6/docs/OUTCOME_CONTROL_V1.md#L43-L46)

### 配布物そのものを検証する

**V08**　`READY`　横断・配布パッケージ　｜　実装依存 **中**

- **入出力**　元ファイル、配布ZIP、入力例、期待報告 → 再構築時のバイト一致、同梱物での再現性、参照報告との差
- **禁止・危険**　開発元の動作だけで配布物を合格にしない。本番データ・実配布は対象外
- **レビュー**　一時領域での検査設計と4回分の期待値を確認
- **復旧**　一時領域の後片付けあり。配布後の回収は未記載
- **次**　同梱例と期待報告の参照先を1組確認

**根拠**　現行資料

- RTS-Signal-Feeds/tests/test_agensi_package.py　[18–44行](https://github.com/nobutakayamauchi/RTS-Signal-Feeds/blob/8cc011416c52608356b55e0e310c6c05a5db2ee9/tests/test_agensi_package.py#L18-L44)・[46–64行](https://github.com/nobutakayamauchi/RTS-Signal-Feeds/blob/8cc011416c52608356b55e0e310c6c05a5db2ee9/tests/test_agensi_package.py#L46-L64)

### 再試行と衝突時の不変条件を確かめる

**V09**　`READY`　横断・一括取込の回帰試験　｜　実装依存 **中**

- **入出力**　一時DB、正常・重複・同時刻異値の例 → 不正混在なら全件未登録、同じ再送なら不変、衝突後は先行値保持という期待表
- **禁止・危険**　実データで試さない。終了コードだけでは部分登録や二重計上を見逃す
- **レビュー**　入力前後の報告と件数を比較
- **復旧**　不正バッチ単位で取消を期待。本番データの復元手順ではない
- **次**　既存テストから混在時と登録後の期待値を分けて読む

**根拠**　現行資料

- RTS-Signal-Feeds/tests/test_signal_watch.py　[21–38行](https://github.com/nobutakayamauchi/RTS-Signal-Feeds/blob/8cc011416c52608356b55e0e310c6c05a5db2ee9/tests/test_signal_watch.py#L21-L38)・[78–96行](https://github.com/nobutakayamauchi/RTS-Signal-Feeds/blob/8cc011416c52608356b55e0e310c6c05a5db2ee9/tests/test_signal_watch.py#L78-L96)

[分類別索引に戻る](#分類別索引)

## 個別の運用

[L02 実装の主張を一次資料へ戻す](#実装の主張を一次資料へ戻す) ・ [L04 動画の完了報告を検査項目に戻す](#動画の完了報告を検査項目に戻す) ・ [L05 依頼の受付と書込承認の差を調べる](#依頼の受付と書込承認の差を調べる)

### 実装の主張を一次資料へ戻す

**L02**　`READY`　横断・公開文面の点検　｜　実装依存 **低**

- **入出力**　公開文面の主張1件、該当する技術資料と現状 → 一致・相違・未確認の根拠メモ
- **禁止・危険**　紹介文だけで機能を断言しない。販売文に合わせて実装を変更しない。非公開情報を混ぜない
- **レビュー**　不明な価格・提供条件は保留。公開や条件変更は別の人間判断
- **復旧**　公開前の草案を差し戻す
- **次**　1件の機能説明から実装側の参照先まで追う

**根拠**　現行資料

- nobutakayamauchi/AGENTS.md　[15–31行](https://github.com/nobutakayamauchi/nobutakayamauchi/blob/7e13e7fe333d2caa742c560b5485b858e015de92/AGENTS.md#L15-L31)
- limit-development/AGENTS.md　[6–25行](https://github.com/nobutakayamauchi/limit-development/blob/eedd7bb5b26a8a92d67a9a2d0de9a6bd467a99e8/AGENTS.md#L6-L25)
- sales-catalog/AGENTS.md　[6–26行](https://github.com/nobutakayamauchi/sales-catalog/blob/891f993aa7fd097d369b8b7465051111d838dd1c/AGENTS.md#L6-L26)
- rts01-offer/AGENTS.md　[28–35行](https://github.com/nobutakayamauchi/rts01-offer/blob/121621dd0be9169ca0e4b84c7ad5f765e83ddf73/AGENTS.md#L28-L35)・[51–60行](https://github.com/nobutakayamauchi/rts01-offer/blob/121621dd0be9169ca0e4b84c7ad5f765e83ddf73/AGENTS.md#L51-L60)

### 動画の完了報告を検査項目に戻す

**L04**　`MOVE`　個別・動画成果物　｜　実装依存 **高**

- **入出力**　素材、演出、音、寸法、尺、実行結果と成果物 → 自動検査済み・記録のみ・目視聴取待ちの対応
- **禁止・危険**　実行成功だけで演出や音の適切さを断定しない。対象YAMLの尺は出力のみ
- **レビュー**　音声・形式・寸法の検査条件、MP4の有無と依頼仕様を突き合わせる
- **復旧**　不合格は完了保留。制作物の復元手順は未記載
- **次**　音声ストリームと指定効果音の確認を分ける

**根拠**　現行資料

- render-worker/AGENTS.md　[54–91行](https://github.com/nobutakayamauchi/render-worker/blob/8bc68fa4a064b8b93d434244bf0d012673ad2ca0/AGENTS.md#L54-L91)
- render-worker/.github/workflows/render.yml　[44–63行](https://github.com/nobutakayamauchi/render-worker/blob/8bc68fa4a064b8b93d434244bf0d012673ad2ca0/.github/workflows/render.yml#L44-L63)

### 依頼の受付と書込承認の差を調べる

**L05**　`RISKY`　個別・実装依頼と自動反映　｜　実装依存 **高**

- **入出力**　承認規定、既存の実装指示とワークフロー定義 → 自動反映に至る条件と承認記録の不足点
- **禁止・危険**　起動・転用・権限変更をしない。差分がmainへ直接反映され、後続処理につながり得る
- **レビュー**　文書はpush前の明示確認を要求。定義だけでは個別承認の担保を確認できない
- **復旧**　反映後の復旧手順は当該箇所に未記載
- **次**　承認を示す記録の所在だけを確認候補に残す

**根拠**　現行資料

- render-worker/AGENTS.md　[24–34行](https://github.com/nobutakayamauchi/render-worker/blob/8bc68fa4a064b8b93d434244bf0d012673ad2ca0/AGENTS.md#L24-L34)
- render-worker/.github/workflows/ultimate-loop-intake.yml　[101–121行](https://github.com/nobutakayamauchi/render-worker/blob/8bc68fa4a064b8b93d434244bf0d012673ad2ca0/.github/workflows/ultimate-loop-intake.yml#L101-L121)・[136–190行](https://github.com/nobutakayamauchi/render-worker/blob/8bc68fa4a064b8b93d434244bf0d012673ad2ca0/.github/workflows/ultimate-loop-intake.yml#L136-L190)

[分類別索引に戻る](#分類別索引)

## 履歴の参照

[R01 旧開発の復帰単位を読み取る](#旧開発の復帰単位を読み取る) ・ [R02 旧記録の権限解釈を退ける](#旧記録の権限解釈を退ける) ・ [R03 初回の試験記録を保存する](#初回の試験記録を保存する)

### 旧開発の復帰単位を読み取る

**R01**　`ARCHIVE`　旧RTS・履歴参照　｜　実装依存 **低**

- **入出力**　旧作業区分、差分の共有状態、復帰点 → 実装・整理・修理を分け、1作業を1復帰単位とした経緯
- **禁止・危険**　凍結された開発の再開や共有履歴の書き換えに使わない。周辺サービスの状態は別
- **レビュー**　再開には新たな根拠が必要。現行判断は Evolution と方法原典を参照
- **復旧**　旧資料は作業内差分の破棄、共有後の履歴を残す取消、安定点への復帰を区別
- **次**　現行手順に復帰点の欄があるか比較

**根拠**　履歴と照合先

- RTS/README.md　[3–15行](https://github.com/nobutakayamauchi/RTS/blob/8504b6914028a447b9507b46895a96de31621d01/README.md#L3-L15)
- RTS/docs/audit/RTS_DEVELOPMENT_FREEZE_2026-08-09.md　[22–55行](https://github.com/nobutakayamauchi/RTS/blob/8504b6914028a447b9507b46895a96de31621d01/docs/audit/RTS_DEVELOPMENT_FREEZE_2026-08-09.md#L22-L55)
- RTS/AGENTS.md　[50–103行](https://github.com/nobutakayamauchi/RTS/blob/8504b6914028a447b9507b46895a96de31621d01/AGENTS.md#L50-L103)
- RTS/ROLLBACK_RULEBOOK.md　[10–65行](https://github.com/nobutakayamauchi/RTS/blob/8504b6914028a447b9507b46895a96de31621d01/ROLLBACK_RULEBOOK.md#L10-L65)

### 旧記録の権限解釈を退ける

**R02**　`STALE`　個別・旧連携記録　｜　実装依存 **高**

- **入出力**　旧検証記録、現行候補契約、JSONスキーマ → 旧記述とv1の差分
- **禁止・危険**　旧記録の限定実行可を現在の許可にしない。v1では実行・外部作用・昇格の3値がfalse固定
- **レビュー**　構造はスキーマ、意味は契約本文で照合。実際の権限は別の信頼できる境界が必要
- **復旧**　旧記録を保存し権限の解釈だけ失効扱い
- **次**　旧記述から3項目の現行定義を逆引き

**根拠**　履歴と照合先

- RTS-Evolution/docs/FIRST_VERTICAL_SLICE_EVIDENCE_2026-09-05.md　[71–103行](https://github.com/nobutakayamauchi/RTS-Evolution/blob/79b023ffe194659927fe5045bef7e881aaf62be5/docs/FIRST_VERTICAL_SLICE_EVIDENCE_2026-09-05.md#L71-L103)
- RTS-Evolution/contracts/INTEROP_CONTRACT_V1.md　[15–35行](https://github.com/nobutakayamauchi/RTS-Evolution/blob/79b023ffe194659927fe5045bef7e881aaf62be5/contracts/INTEROP_CONTRACT_V1.md#L15-L35)・[336–342行](https://github.com/nobutakayamauchi/RTS-Evolution/blob/79b023ffe194659927fe5045bef7e881aaf62be5/contracts/INTEROP_CONTRACT_V1.md#L336-L342)
- RTS-Evolution/contracts/interop-envelope-v1.schema.json　[31–32行](https://github.com/nobutakayamauchi/RTS-Evolution/blob/79b023ffe194659927fe5045bef7e881aaf62be5/contracts/interop-envelope-v1.schema.json#L31-L32)

### 初回の試験記録を保存する

**R03**　`ARCHIVE`　個別・過去のSkills点検　｜　実装依存 **低**

- **入出力**　初回の導入・依頼書式・反映方法の点検記録 → 当時の評価項目と追試の候補
- **禁止・危険**　過去の合格を現版の証明にしない。現行の手順本文に具体的な記載が残るとは限らない
- **レビュー**　現在の定義で個別に再確認
- **復旧**　旧記録をそのまま残す
- **次**　どこまで現行の単独資料で判断できるか確認

**根拠**　履歴と照合先

- RTS-Skills-/rts-skills/docs/TEST_RESULTS_ROUND_1.md　[3–18行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/docs/TEST_RESULTS_ROUND_1.md#L3-L18)
- RTS-Skills-/rts-skills/bundles/bugfix.md　[1–32行](https://github.com/nobutakayamauchi/RTS-Skills-/blob/3ff77d85806e7aa44a67526da7c82f67d5e89a98/rts-skills/bundles/bugfix.md#L1-L32)

[分類別索引に戻る](#分類別索引)

## 未統合の提案

[K01 同名の草案と現行の棚卸しを分ける](#同名の草案と現行の棚卸しを分ける) ・ [K02 作業量と中止条件を点検する](#作業量と中止条件を点検する) ・ [K03 作業の再開に必要な情報を照合する](#作業の再開に必要な情報を照合する) ・ [K04 試験番号と完了条件を突き合わせる](#試験番号と完了条件を突き合わせる) ・ [K05 承認の対象と範囲を照合する](#承認の対象と範囲を照合する) ・ [K06 接続先ごとの制約を確認する](#接続先ごとの制約を確認する) ・ [K07 交代前後で条件が変わらないか見る](#交代前後で条件が変わらないか見る) ・ [K08 正本の保護条件を確認する](#正本の保護条件を確認する) ・ [K09 展開前提を審査対象に留める](#展開前提を審査対象に留める) ・ [K10 外部処理の承認案を対照する](#外部処理の承認案を対照する) ・ [K11 個人メモと公開用の提案を区別する](#個人メモと公開用の提案を区別する)

### 同名の草案と現行の棚卸しを分ける

**K01**　`DRAFT`　PR #2・文書の版管理　｜　実装依存 **低**

- **入出力**　草案台帳、アーキテクチャ、派生HTML → 13項目の参照と既存案の対応メモ
- **禁止・危険**　草案内の設計承認をmainへの統合や全体採用と読まない。HTMLは表示用
- **レビュー**　草案のチェックリストで内部整合を審査。人の判断前に昇格させない
- **復旧**　main と草案を別版のまま保持
- **次**　差がある行だけを元の13項目へ逆引き

**根拠**　未統合案

- rts-dev-protocol PR #2/docs/inventory/dev_protocol_inventory.md　[1–31行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/inventory/dev_protocol_inventory.md#L1-L31)
- rts-dev-protocol PR #2/docs/architecture/RTS_DEVELOPMENT_KERNEL_V1.md　[250–264行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/architecture/RTS_DEVELOPMENT_KERNEL_V1.md#L250-L264)
- rts-dev-protocol PR #2/docs/html/RTS_DEVELOPMENT_KERNEL_V1.html　[全文](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/html/RTS_DEVELOPMENT_KERNEL_V1.html)
- rts-dev-protocol PR #2/docs/NEXT.md　[48–69行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/NEXT.md#L48-L69)

### 作業量と中止条件を点検する

**K02**　`DRAFT`　PR #2・開発サイクル案　｜　実装依存 **低**

- **入出力**　目的、範囲、試験、作業上限 → 1単位の証拠・不明点・停止判断
- **禁止・危険**　草案の回数上限を全体に強制しない。自動試験のみで人の判断を代替しない
- **レビュー**　必須試験・必要な人の検証・残件・復帰可否を確認
- **復旧**　新証拠なしの反復は中止し範囲を見直す
- **次**　原則と埋め込み済みの数値を分けて照合

**根拠**　未統合案

- rts-dev-protocol PR #2/docs/contracts/DEVELOPMENT_KERNEL_CORE_CONSTITUTION_V1.md　[90–110行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/DEVELOPMENT_KERNEL_CORE_CONSTITUTION_V1.md#L90-L110)・[136–159行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/DEVELOPMENT_KERNEL_CORE_CONSTITUTION_V1.md#L136-L159)・[222–245行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/DEVELOPMENT_KERNEL_CORE_CONSTITUTION_V1.md#L222-L245)

### 作業の再開に必要な情報を照合する

**K03**　`DRAFT`　PR #2・案件と状態のひな型　｜　実装依存 **中**

- **入出力**　仕様、読み書きの範囲、基準版、実施済み事項、不明点 → 案件票と再開状態の対応
- **禁止・危険**　初期値や仮の版を承認・復旧の証明にしない。STATE は復帰可としつつ版が仮値
- **レビュー**　本人の仕様確定と復帰点を照合
- **復旧**　案には限定した変更の取消・未統合PRの終了を記載。実効性未確認
- **次**　両方の基準版欄が実値か点検

**根拠**　未統合案

- rts-dev-protocol PR #2/templates/PROJECT.template.yaml　[12–65行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/PROJECT.template.yaml#L12-L65)
- rts-dev-protocol PR #2/templates/STATE.template.yaml　[4–42行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/STATE.template.yaml#L4-L42)・[50–66行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/STATE.template.yaml#L50-L66)

### 試験番号と完了条件を突き合わせる

**K04**　`DRAFT`　PR #2・試験票のひな型　｜　実装依存 **中**

- **入出力**　試験ID、期待と実測、証拠分類、必須指定 → 自動・人手・推定・未確認等の区分と欠落表
- **禁止・危険**　NOT_RUNを合格扱いしない。人手必須リストが空でも承認免除とは限らない
- **レビュー**　最低条件、保護対象と復帰点、案件ごとの人手検査の要否を確認
- **復旧**　T05 は復帰可否の試験欄で未実施
- **次**　試験票の `H01`の必須指定と完了条件を比較

**根拠**　未統合案

- rts-dev-protocol PR #2/templates/TESTS.template.yaml　[7–34行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/TESTS.template.yaml#L7-L34)・[49–98行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/TESTS.template.yaml#L49-L98)

### 承認の対象と範囲を照合する

**K05**　`DRAFT`　PR #2・承認記録のひな型　｜　実装依存 **低**

- **入出力**　判断者、対象、仕様・状態・試験の識別値、証拠、時点 → 未決事項と復帰点を含む判断記録案
- **禁止・危険**　自己承認や過去の承認の転用は禁止。記録を操作権限に見立てない
- **レビュー**　不足・古い承認・対象不一致では停止し人が別途判断
- **復旧**　記録に復帰点の欄あり。復元方法は案件別
- **次**　承認された範囲を1例で識別できるか照合

**根拠**　未統合案

- rts-dev-protocol PR #2/docs/contracts/HUMAN_AUTHORITY_CONTRACT_V1.md　[15–50行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/HUMAN_AUTHORITY_CONTRACT_V1.md#L15-L50)・[52–89行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/HUMAN_AUTHORITY_CONTRACT_V1.md#L52-L89)

### 接続先ごとの制約を確認する

**K06**　`DRAFT`　PR #2・接続の契約案　｜　実装依存 **中**

- **入出力**　接続部の版、リポジトリの保護区分、証拠、許可範囲 → 共通契約・区分・個別設定の整合メモ
- **禁止・危険**　未検証の接続、自己承認、保護水準の自動引下げは不可。個別設定で権限が広がる恐れ
- **レビュー**　区分変更は理由・影響・人の判断を確認
- **復旧**　復帰計画が必要。個別ひな型の復帰確認はfalse
- **次**　共通の禁止事項が個別欄でも保持されるか読む

**根拠**　未統合案

- rts-dev-protocol PR #2/docs/contracts/ADAPTER_CONTRACT_V1.yaml　[60–95行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/ADAPTER_CONTRACT_V1.yaml#L60-L95)
- rts-dev-protocol PR #2/docs/policies/REPOSITORY_CLASS_POLICY_V1.yaml　[5–11行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/policies/REPOSITORY_CLASS_POLICY_V1.yaml#L5-L11)・[78–94行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/policies/REPOSITORY_CLASS_POLICY_V1.yaml#L78-L94)
- rts-dev-protocol PR #2/templates/REPOSITORY_ADAPTER.template.yaml　[48–92行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/REPOSITORY_ADAPTER.template.yaml#L48-L92)

### 交代前後で条件が変わらないか見る

**K07**　`DRAFT`　PR #2・モデル交代の比較案　｜　実装依存 **中**

- **入出力**　従来の版と役割、新候補の特性、架空試験 → 互換・制限付き・不可の判断材料
- **禁止・危険**　無断交代や成功条件の変更をしない。試験結果から利用許可を推論しない
- **レビュー**　候補の初期状態は未承認。人が役割を判断
- **復旧**　旧状態と版を保持。復元試験の結果は未確認
- **再確認**　PR #2 の `e65c44e` では[移行方針](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/e65c44ed4237ffd732241983b8b24e661cebd503/docs/policies/MODEL_MIGRATION_POLICY_V1.yaml#L41-L64)と[試験票](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/e65c44ed4237ffd732241983b8b24e661cebd503/templates/TESTS.template.yaml#L84-L126)の試験群・C01〜C10・各要件が一致。ひな型の結果は全て `NOT_RUN`。
- **次**　[担当交代時の確認例](../checklists/pr_review_checklist.md#担当aiが途中で変わるとき)で中断後の再開を試す。架空データでの練習と異なるモデルによる実地の復元は別々に記録する。

**根拠**　未統合案

- rts-dev-protocol PR #2/docs/policies/MODEL_MIGRATION_POLICY_V1.yaml　[36–103行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/policies/MODEL_MIGRATION_POLICY_V1.yaml#L36-L103)
- rts-dev-protocol PR #2/templates/AI_PROFILE.template.yaml　[1–55行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/AI_PROFILE.template.yaml#L1-L55)
- rts-dev-protocol PR #2/templates/TESTS.template.yaml　[74–89行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/TESTS.template.yaml#L74-L89)

### 正本の保護条件を確認する

**K08**　`RISKY`　PR #2・旧RTSへの接続案　｜　実装依存 **高**

- **入出力**　対象の分類、重複、基準版、明示判断の有無 → BLOCKEDの理由までを記録
- **禁止・危険**　RTSの変更・正本化・履歴操作・復元時依存は不可。提案許可と採用許可の混同が重大
- **レビュー**　草案は前提調査と二段階の本人判断を分離。解除根拠は今回未確認
- **復旧**　対象を限定した復帰点が前提。未検証
- **次**　草案が列挙する未充足条件の所在だけ残す

**根拠**　未統合案

- rts-dev-protocol PR #2/docs/contracts/RTS_TRUST_CORE_ADAPTER_DRAFT_V1.md　[1–8行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/RTS_TRUST_CORE_ADAPTER_DRAFT_V1.md#L1-L8)・[100–124行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/RTS_TRUST_CORE_ADAPTER_DRAFT_V1.md#L100-L124)・[150–159行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/contracts/RTS_TRUST_CORE_ADAPTER_DRAFT_V1.md#L150-L159)

### 展開前提を審査対象に留める

**K09**　`RISKY`　PR #2・他リポジトリへの展開案　｜　実装依存 **高**

- **入出力**　草案の進行順、対象別の証拠と決裁 → 未審査の展開条件一覧
- **禁止・危険**　他リポジトリへの一括展開・自動同期・無断の試行をしない。対象外の動作まで変わり得る
- **レビュー**　対象ごとに証拠と人の判断を求める案。[初回の試行記録](https://github.com/nobutakayamauchi/rts-dev-protocol/pull/2#issuecomment-5174953701) では、同一モデル・同一セッションで中断後に復元できた。異なるモデルでの復元と他のリポジトリへの展開承認は未確認
- **復旧**　対象ごとに復帰点を求める案。ロールバックの実施は未確認
- **次**　main の次工程との差だけを記録

**根拠**　未統合案

- rts-dev-protocol PR #2/docs/NEXT.md　[3–46行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/NEXT.md#L3-L46)・[61–73行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/docs/NEXT.md#L61-L73)
- rts-dev-protocol/AGENTS.md　[27–33行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/06e6e699f756194c6132717b02580e75a645d605/AGENTS.md#L27-L33)

### 外部処理の承認案を対照する

**K10**　`RISKY`　PR #3・AGEのPR #78　｜　実装依存 **高**

- **入出力**　入力の検査記録、費用上限、影響、承認対象 → 共通の確認順と接続側の拒否条件の比較
- **禁止・危険**　審査中の必須表記を現行規則にしない。課金・公開・外部更新・再試行を伴い得る
- **レビュー**　両案とも対象にひも付く一回限りの明示承認を想定。変更時は再判断
- **復旧**　事前に取消・復帰・後片付けを示す案。外部作用を戻せる保証なし
- **次**　同じ入力が変わった場合の失効条件を文面で比較

**根拠**　未統合案

- rts-dev-protocol PR #3/README.md　[43–57行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/8ba1e3e267d8d76ce96f7a33a3e0cd4e4b75f86b/README.md#L43-L57)
- rts-dev-protocol PR #3/docs/security_cost_approval_protocol.md　[3–19行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/8ba1e3e267d8d76ce96f7a33a3e0cd4e4b75f86b/docs/security_cost_approval_protocol.md#L3-L19)・[39–72行](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/8ba1e3e267d8d76ce96f7a33a3e0cd4e4b75f86b/docs/security_cost_approval_protocol.md#L39-L72)
- RTS-AGE PR #78/docs/SECURITY_COST_APPROVAL_GATE.md　[3–16行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6f6c2428794e061e24f5f58288351ecf5d2683f/docs/SECURITY_COST_APPROVAL_GATE.md#L3-L16)・[35–61行](https://github.com/nobutakayamauchi/RTS-AGE/blob/c6f6c2428794e061e24f5f58288351ecf5d2683f/docs/SECURITY_COST_APPROVAL_GATE.md#L35-L61)

### 個人メモと公開用の提案を区別する

**K11**　`MOVE`　AGEのPR #73・提案受付の案　｜　実装依存 **高**

- **入出力**　人が公開用に選んだ提案1件という想定 → 未確認・審査用に限る整理案
- **禁止・危険**　保管庫の読取・同期や公開操作は対象外。ノートやチェック欄から承認を推定しない
- **レビュー**　人の確認が前提。受入契約だけの草案
- **復旧**　不適合は受付保留。外部公開後の回収手順は未記載
- **次**　ローカルな参照と外部の受付範囲を区別しておく

**根拠**　未統合案

- RTS-AGE PR #73/docs/ingress/OBSIDIAN_INTAKE_CONTRACT_V1.md　[5–36行](https://github.com/nobutakayamauchi/RTS-AGE/blob/a0c9cad149fe835d405d7821e53a307989392264/docs/ingress/OBSIDIAN_INTAKE_CONTRACT_V1.md#L5-L36)・[110–125行](https://github.com/nobutakayamauchi/RTS-AGE/blob/a0c9cad149fe835d405d7821e53a307989392264/docs/ingress/OBSIDIAN_INTAKE_CONTRACT_V1.md#L110-L125)・[206–221行](https://github.com/nobutakayamauchi/RTS-AGE/blob/a0c9cad149fe835d405d7821e53a307989392264/docs/ingress/OBSIDIAN_INTAKE_CONTRACT_V1.md#L206-L221)

[分類別索引に戻る](#分類別索引)
