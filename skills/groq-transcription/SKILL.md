---
name: groq-transcription
description: Use when transcribing audio files to text quickly without a GPU, using Groq API with Whisper large-v3. Use when local transcription is too slow, no GPU is available, or fast turnaround is needed.
---

# Groq Audio Transcription

## Overview

Groq APIのクラウドGPUでWhisper large-v3を実行し、音声を高速文字起こしする。
GPUなし環境でも音声1分 → 約1〜3秒で処理できる。

**無料枠:** 7,200秒/日（約2時間）

## セットアップ

### 1. APIキー取得
https://console.groq.com でアカウント作成 → API Keys → Create API Key

### 2. 環境変数に設定
```bash
export GROQ_API_KEY="gsk_xxxxxxxxxxxx"
# 永続化する場合は ~/.bashrc や ~/.zshrc に追記
```

### 3. パッケージ確認
```bash
pip install groq  # インストール済み: groq==1.1.2
```

## 基本的な使い方

```python
from groq import Groq

client = Groq()  # GROQ_API_KEY環境変数を自動参照

with open("audio.mp3", "rb") as f:
    result = client.audio.transcriptions.create(
        model="whisper-large-v3",
        file=f,
        language="ja",          # 日本語指定（省略すると自動検出）
        response_format="text", # "text" or "json" or "verbose_json"
    )

print(result)
```

## 対応フォーマット

`mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `wav`, `webm`

最大ファイルサイズ: **25MB**

## 翻訳も同時にしたい場合

```python
# 日本語音声 → 英語テキスト
result = client.audio.translations.create(
    model="whisper-large-v3",
    file=open("audio.mp3", "rb"),
)
print(result.text)
```

## タイムスタンプ付きで取得したい場合

```python
result = client.audio.transcriptions.create(
    model="whisper-large-v3",
    file=open("audio.mp3", "rb"),
    language="ja",
    response_format="verbose_json",
    timestamp_granularities=["segment"],  # "word" も可
)

for seg in result.segments:
    print(f"[{seg.start:.1f}s - {seg.end:.1f}s] {seg.text}")
```

## コマンドラインから使う場合

```python
# transcribe.py として保存して使う
import sys
from groq import Groq

client = Groq()
audio_file = sys.argv[1]

with open(audio_file, "rb") as f:
    result = client.audio.transcriptions.create(
        model="whisper-large-v3",
        file=f,
        language="ja",
    )

print(result)
```

```bash
python3 transcribe.py 会議録音.mp3
```

## Quick Reference

| 項目 | 値 |
|------|-----|
| モデル | `whisper-large-v3` |
| 無料枠 | 7,200秒/日 |
| 最大ファイルサイズ | 25MB |
| 処理速度 | 音声1分 → 約1〜3秒 |
| 対応言語 | 99言語（自動検出も可） |

## よくあるエラー

| エラー | 原因と対処 |
|--------|-----------|
| `AuthenticationError` | APIキー未設定。`export GROQ_API_KEY=...` を実行 |
| `RateLimitError` | 無料枠超過。翌日リセットを待つか有料プランへ |
| `InvalidRequestError` | ファイルが25MB超過。ファイルを分割する |
