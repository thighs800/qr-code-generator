"""
QRコード生成器 - Streamlit Webアプリ

このファイルは、Streamlitを使ったWebアプリのメインファイルです。
OOPで設計したQRコード生成器クラスを実際に使用します。

実行方法:
    streamlit run app.py
"""

import streamlit as st
from qr_types import QRCodeGeneratorFactory
from io import BytesIO
import base64


def main():
    """メインアプリケーション"""
    # ページ設定
    st.set_page_config(
        page_title="QRコード生成器",
        page_icon="📱",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # タイトルとヘッダー
    st.title("📱 QRコード生成器")
    st.markdown("---")
    st.markdown("**Pythonのオブジェクト指向プログラミング（OOP）学習プロジェクト**")
    
    # サイドバーの設定
    setup_sidebar()
    
    # メインコンテンツ
    setup_main_content()


def setup_sidebar():
    """サイドバーの設定"""
    st.sidebar.header("⚙️ 設定")
    
    # QRコードタイプの選択
    st.session_state.qr_type = st.sidebar.selectbox(
        "QRコードの種類",
        options=['text', 'url', 'wifi', 'contact'],
        format_func=lambda x: {
            'text': '📝 テキスト',
            'url': '🌐 URL',
            'wifi': '📶 WiFi設定',
            'contact': '👤 連絡先'
        }[x]
    )
    
    st.sidebar.markdown("---")
    
    # カスタマイズ設定
    st.sidebar.subheader("🎨 カスタマイズ")
    
    # サイズ設定
    st.session_state.box_size = st.sidebar.slider(
        "QRコードサイズ",
        min_value=5,
        max_value=20,
        value=10,
        help="QRコードのボックスサイズを調整"
    )
    
    # 色設定
    col1, col2 = st.sidebar.columns(2)
    with col1:
        st.session_state.fill_color = st.color_picker(
            "前景色",
            value="#000000",
            help="QRコードの色"
        )
    with col2:
        st.session_state.back_color = st.color_picker(
            "背景色",
            value="#FFFFFF",
            help="背景の色"
        )
    
    # 学習情報
    st.sidebar.markdown("---")
    st.sidebar.subheader("📚 OOP学習ポイント")
    st.sidebar.markdown("""
    **このアプリで学べるOOP概念:**
    - クラス設計
    - 継承 (Inheritance)
    - カプセル化 (Encapsulation)
    - ポリモーフィズム (Polymorphism)
    - ファクトリーパターン
    """)


def setup_main_content():
    """メインコンテンツの設定"""
    
    # 2カラムレイアウト
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📥 入力")
        setup_input_section()
    
    with col2:
        st.subheader("📤 出力")
        setup_output_section()


def setup_input_section():
    """入力セクションの設定"""
    qr_type = st.session_state.get('qr_type', 'text')
    
    # QRコードタイプ別の入力フォーム
    if qr_type == 'text':
        setup_text_input()
    elif qr_type == 'url':
        setup_url_input()
    elif qr_type == 'wifi':
        setup_wifi_input()
    elif qr_type == 'contact':
        setup_contact_input()


def setup_text_input():
    """テキスト入力フォーム"""
    st.markdown("**📝 テキストQRコード**")
    
    st.session_state.input_data = st.text_area(
        "テキストを入力してください",
        height=150,
        placeholder="ここにテキストを入力..."
    )
    
    # 使用例
    with st.expander("💡 使用例"):
        st.code("""
例:
- メッセージ
- 住所
- その他のテキスト情報
        """)


def setup_url_input():
    """URL入力フォーム"""
    st.markdown("**🌐 URLQRコード**")
    
    st.session_state.input_data = st.text_input(
        "URLを入力してください",
        placeholder="https://example.com"
    )
    
    # 使用例
    with st.expander("💡 使用例"):
        st.code("""
例:
- https://github.com/username/repository
- https://www.example.com
- example.com (自動でhttps://が付加されます)
        """)


def setup_wifi_input():
    """WiFi設定入力フォーム"""
    st.markdown("**📶 WiFi設定QRコード**")
    
    # WiFi設定フォーム
    wifi_ssid = st.text_input("ネットワーク名 (SSID)", placeholder="MyWiFiNetwork")
    wifi_password = st.text_input("パスワード", type="password", placeholder="パスワード")
    wifi_security = st.selectbox("セキュリティタイプ", ['WPA', 'WEP', 'nopass'])
    
    # データを結合
    if wifi_ssid:
        st.session_state.input_data = f"{wifi_ssid},{wifi_password},{wifi_security}"
    else:
        st.session_state.input_data = ""
    
    # 使用例
    with st.expander("💡 使用例"):
        st.markdown("""
**WiFi QRコードをスキャンすると:**
- 自動でWiFiネットワークに接続
- パスワード入力が不要
- ゲスト用WiFi共有に便利
        """)


def setup_contact_input():
    """連絡先入力フォーム"""
    st.markdown("**👤 連絡先QRコード**")
    
    # 連絡先フォーム
    contact_name = st.text_input("名前 *", placeholder="山田太郎")
    contact_phone = st.text_input("電話番号", placeholder="090-1234-5678")
    contact_email = st.text_input("メールアドレス", placeholder="example@email.com")
    contact_org = st.text_input("会社・組織", placeholder="株式会社サンプル")
    contact_title = st.text_input("役職", placeholder="エンジニア")
    
    # データを結合
    if contact_name:
        contact_data = [contact_name, contact_phone, contact_email, contact_org, contact_title]
        st.session_state.input_data = ",".join(contact_data)
    else:
        st.session_state.input_data = ""
    
    # 使用例
    with st.expander("💡 使用例"):
        st.markdown("""
**連絡先QRコードをスキャンすると:**
- 名刺の代わりに使用
- 連絡先アプリに自動追加
- 名刺交換の効率化
        """)


def setup_output_section():
    """出力セクションの設定"""
    input_data = st.session_state.get('input_data', '')
    
    if not input_data or not input_data.strip():
        st.info("👈 左側で情報を入力してください")
        return
    
    # QRコード生成ボタン
    if st.button("🚀 QRコード生成", type="primary", use_container_width=True):
        generate_qr_code(input_data)


def generate_qr_code(input_data: str):
    """QRコードを生成して表示"""
    try:
        # セッションステートから設定を取得
        qr_type = st.session_state.get('qr_type', 'text')
        box_size = st.session_state.get('box_size', 10)
        fill_color = st.session_state.get('fill_color', '#000000')
        back_color = st.session_state.get('back_color', '#FFFFFF')
        
        # QRコード生成器を作成（ファクトリーパターン使用）
        with st.spinner('QRコードを生成中...'):
            generator = QRCodeGeneratorFactory.create_generator(
                qr_type,
                box_size=box_size
            )
            
            # 色の設定
            generator.set_colors(fill_color, back_color)
            
            # QRコード生成
            qr_image = generator.generate_qr_code(input_data)
            
            # 画像をバイト配列に変換
            img_buffer = BytesIO()
            qr_image.save(img_buffer, format='PNG')
            img_bytes = img_buffer.getvalue()
        
        # 成功メッセージ
        st.success("✅ QRコード生成完了!")
        
        # QRコード画像の表示
        st.image(img_bytes, caption="生成されたQRコード", use_column_width=True)
        
        # ダウンロードボタン
        st.download_button(
            label="💾 QRコードをダウンロード",
            data=img_bytes,
            file_name=f"qrcode_{qr_type}.png",
            mime="image/png",
            use_container_width=True
        )
        
        # 生成情報の表示
        with st.expander("📋 生成情報"):
            st.write(f"**QRコードタイプ:** {qr_type}")
            st.write(f"**サイズ:** {box_size}")
            st.write(f"**色:** 前景色 {fill_color}, 背景色 {back_color}")
            st.write(f"**データ長:** {len(input_data)} 文字")
    
    except Exception as e:
        st.error(f"❌ エラーが発生しました: {str(e)}")
        st.info("💡 入力データの形式を確認してください")


def show_oop_explanation():
    """OOP説明セクション"""
    st.markdown("---")
    st.subheader("🎓 オブジェクト指向プログラミング（OOP）について")
    
    tab1, tab2, tab3, tab4 = st.tabs(["📚 基本概念", "🏗️ クラス設計", "🔄 継承", "🏭 ファクトリーパターン"])
    
    with tab1:
        st.markdown("""
        ### OOPの4つの基本概念
        
        **1. カプセル化 (Encapsulation)**
        - データとメソッドをクラス内にまとめる
        - プライベート属性で内部実装を隠蔽
        
        **2. 継承 (Inheritance)**
        - 既存クラスの機能を新しいクラスで拡張
        - コードの再利用性を高める
        
        **3. ポリモーフィズム (Polymorphism)**
        - 同じインターフェースで異なる処理を実行
        - 柔軟で拡張しやすい設計
        
        **4. 抽象化 (Abstraction)**
        - 複雑な実装を単純なインターフェースで隠す
        - 使いやすいAPIの提供
        """)
    
    with tab2:
        st.markdown("""
        ### このアプリのクラス設計
        
        ```python
        # 抽象基底クラス
        class QRCodeGenerator(ABC):
            # 共通機能の実装
        
        # 具体実装クラス
        class TextQRCodeGenerator(QRCodeGenerator):
        class URLQRCodeGenerator(QRCodeGenerator):
        class WiFiQRCodeGenerator(QRCodeGenerator):
        class ContactQRCodeGenerator(QRCodeGenerator):
        ```
        
        **設計の利点:**
        - 機能ごとの責任分離
        - 新しいQRコードタイプの追加が容易
        - テストとメンテナンスが簡単
        """)
    
    with tab3:
        st.markdown("""
        ### 継承の活用例
        
        **基底クラス:** `QRCodeGenerator`
        - 共通のQRコード生成ロジック
        - カスタマイズ機能（色、サイズ）
        - 抽象メソッド `prepare_data()`
        
        **継承クラス:** `URLQRCodeGenerator`
        - URL検証機能を追加
        - `prepare_data()` をオーバーライド
        - 基底クラスの機能を全て継承
        
        **メリット:**
        - コードの重複を削減
        - 一貫性のあるインターフェース
        - バグ修正が一箇所で済む
        """)
    
    with tab4:
        st.markdown("""
        ### ファクトリーパターン
        
        ```python
        # 動的にクラスを選択
        generator = QRCodeGeneratorFactory.create_generator('url')
        ```
        
        **利点:**
        - クライアントコードが具体クラスに依存しない
        - 新しいタイプの追加が簡単
        - 設定に基づく動的生成
        
        **実用例:**
        - ユーザーの選択に応じてクラスを切り替え
        - 設定ファイルに基づく自動選択
        - プラグイン機能の実装
        """)


if __name__ == "__main__":
    # セッションステートの初期化
    if 'qr_type' not in st.session_state:
        st.session_state.qr_type = 'text'
    if 'input_data' not in st.session_state:
        st.session_state.input_data = ''
    
    # メインアプリケーション実行
    main()
    
    # OOP説明セクション
    show_oop_explanation()