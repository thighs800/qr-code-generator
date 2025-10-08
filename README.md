# QRコード生成器 🚀

## 概要
Pythonのオブジェクト指向プログラミング（OOP）を学習しながら開発したQRコード生成Webアプリです。  
Streamlitを使用して、シンプルで使いやすいインターフェースを提供します。

**Live demo:** https://qr-code-generator-l9fe8kmqzrkj9z9gcfnbzp.streamlit.app

## 機能
- [x] テキストQRコード生成
- [x] URL QRコード生成  
- [x] WiFi設定QRコード生成
- [x] 連絡先QRコード生成
- [x] カスタマイズ機能（サイズ、色等）

## 技術スタック
- **Python 3.8+**
- **Streamlit** - Webアプリフレームワーク
- **qrcode** - QRコード生成ライブラリ
- **Pillow** - 画像処理

## インストールと実行

### 1. 依存関係のインストール
```bash
pip install -r requirements.txt
```

### 2. アプリケーションの起動
```bash
streamlit run app.py
```

## プロジェクト構造
```
qr-code-generator/
├── app.py              # メインのStreamlitアプリ
├── qr_generator.py     # 基底QRコードクラス
├── qr_types.py         # 各種QRコードクラス（継承）
├── requirements.txt    # 依存関係
└── README.md          # このファイル
```

## OOP設計パターン
このプロジェクトでは以下のOOP概念を実践しています：

- **クラス設計**: 機能ごとのクラス分割
- **継承**: 基底クラスからの機能拡張
- **カプセル化**: 内部データの保護
- **ポリモーフィズム**: 共通インターフェース

## ライセンス
MIT License

## 作成者
学習プロジェクトとして作成