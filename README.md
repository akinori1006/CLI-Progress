# CLI-Progress
## 開発目的
実行に要する実行時間が長いプログラムなどで現在実行できているのか、現在どのぐらいまで進んでいるのかが分からないという問題があったため作成しました。

## 実装済み機能
- アニメーションによる処理中表示
- 進捗率表示
- 未定義変数への対応
- ゼロ除算対策
- 警告・終了表示
- マルチスレッドによる並行動作

## 動作環境

Python 3

追加ライブラリ不要

## 使用方法
使いたいプログラム中に.pyの中身丸コピして以下の変数に必要な情報をぶち込んでください。

| 変数名 | 型 | 内容 |
| --- | --- | --- |
| running_now | str | 現在の処理内容 |
| max_num | int | タスクの総数 |
| now_num | int | 完了したタスクの数 |

めんどくさいなら入れなくていいです。警告出て代替表示になるだけです。

### 初期化と実行

```python
CLI_progress_init()

running_now = "Processing"
max_num = 100
now_num = 0

CLI_progress_run()

try:
    for i in range(100):
        time.sleep(0.1)
        now_num = i + 1

finally:
    CLI_progress_stop()
```

## 動作例

```text
[∴]Initializing...  30%
```

進捗情報がない場合

```text
[caution]Insufficient information
[∵]Initializing...  --%
```

終了時

```text
[OK]Initializing...Done
```

## 注意事項
動いてるか確認のために作ったけど別スレッド動作だから実際に動いてるかは知らん。ただの目安。

使いにくいなら自由に変えてもろて。

## さいごに
これといった特徴もない駄作ですがどうぞ。

何もないように頑張って作ってはいますが何かあっても責任はとれませんので実行前にご自身で確認してください。
