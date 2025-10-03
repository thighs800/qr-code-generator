"""
QRコード生成器の継承クラス群

このモジュールは、継承とポリモーフィズムを学習するための
具体的なQRコード生成器クラスを提供します。

OOP概念:
- 継承: 基底クラスの機能を拡張
- ポリモーフィズム: 同じインターフェースで異なる処理
- オーバーライド: 基底クラスのメソッドを再定義
"""

from qr_generator import QRCodeGenerator
from urllib.parse import urlparse
import re
from typing import Dict, Any


class TextQRCodeGenerator(QRCodeGenerator):
    """
    テキスト専用QRコード生成器
    
    OOP学習ポイント:
    - 単純な継承の実装
    - 抽象メソッドの具体的実装
    """
    
    def prepare_data(self, data: str) -> str:
        """
        テキストデータを準備
        
        Args:
            data (str): 入力テキスト
            
        Returns:
            str: 整形されたテキストデータ
        """
        return data.strip()


class URLQRCodeGenerator(QRCodeGenerator):
    """
    URL専用QRコード生成器
    
    OOP学習ポイント:
    - データ検証機能の追加
    - 例外処理の実装
    """
    
    def __init__(self, *args, **kwargs):
        """URLQRCodeGeneratorの初期化"""
        super().__init__(*args, **kwargs)
        # URL検証用の正規表現パターン
        self._url_pattern = re.compile(
            r'^https?://'  # http:// or https://
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
            r'localhost|'  # localhost...
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
            r'(?::\d+)?'  # optional port
            r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    
    def _validate_url(self, url: str) -> bool:
        """
        URLの形式を検証（プライベートメソッド）
        
        Args:
            url (str): 検証するURL
            
        Returns:
            bool: URLが有効かどうか
        """
        return bool(self._url_pattern.match(url))
    
    def prepare_data(self, data: str) -> str:
        """
        URLデータを準備・検証
        
        Args:
            data (str): 入力URL
            
        Returns:
            str: 検証済みのURL
            
        Raises:
            ValueError: 無効なURL形式の場合
        """
        url = data.strip()
        
        # http/httpsスキームが無い場合は自動で付加
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # URL形式の検証
        if not self._validate_url(url):
            raise ValueError(f"無効なURL形式です: {url}")
        
        return url


class WiFiQRCodeGenerator(QRCodeGenerator):
    """
    WiFi設定専用QRコード生成器
    
    OOP学習ポイント:
    - 複雑なデータ構造の処理
    - 辞書を使った設定管理
    - データフォーマットの実装
    """
    
    def __init__(self, *args, **kwargs):
        """WiFiQRCodeGeneratorの初期化"""
        super().__init__(*args, **kwargs)
        # 対応している暗号化タイプ
        self._supported_security = ['WPA', 'WEP', 'nopass']
    
    def _format_wifi_data(self, ssid: str, password: str, security: str, hidden: bool = False) -> str:
        """
        WiFi設定データをQRコード用フォーマットに変換
        
        Args:
            ssid (str): WiFiネットワーク名
            password (str): パスワード
            security (str): セキュリティタイプ
            hidden (bool): 隠しネットワークかどうか
            
        Returns:
            str: QRコード用WiFiデータ
        """
        return f"WIFI:T:{security};S:{ssid};P:{password};H:{'true' if hidden else 'false'};;"
    
    def prepare_data(self, data: str) -> str:
        """
        WiFi設定データを準備
        
        注意: この実装では単純化のため、データは「SSID,パスワード,セキュリティタイプ」
        の形式で渡されることを想定
        
        Args:
            data (str): 「SSID,パスワード,セキュリティタイプ」形式の文字列
            
        Returns:
            str: WiFiQRコード用データ
            
        Raises:
            ValueError: データ形式が不正な場合
        """
        try:
            parts = [part.strip() for part in data.split(',')]
            if len(parts) < 2:
                raise ValueError("WiFiデータは最低でもSSIDとパスワードが必要です")
            
            ssid = parts[0]
            password = parts[1] if len(parts) > 1 else ""
            security = parts[2] if len(parts) > 2 else "WPA"
            
            # セキュリティタイプの検証
            if security not in self._supported_security:
                raise ValueError(f"サポートされていないセキュリティタイプ: {security}")
            
            # SSIDの必須チェック
            if not ssid:
                raise ValueError("SSIDは必須です")
            
            return self._format_wifi_data(ssid, password, security)
            
        except (IndexError, ValueError) as e:
            raise ValueError(f"WiFiデータの形式が不正です: {e}")


class ContactQRCodeGenerator(QRCodeGenerator):
    """
    連絡先情報専用QRコード生成器
    
    OOP学習ポイント:
    - 複雑なオブジェクトの管理
    - vCard形式の実装
    - 柔軟なデータ入力処理
    """
    
    def _format_vcard(self, contact_info: Dict[str, str]) -> str:
        """
        連絡先情報をvCard形式に変換
        
        Args:
            contact_info (Dict[str, str]): 連絡先情報の辞書
            
        Returns:
            str: vCard形式の文字列
        """
        vcard_lines = ["BEGIN:VCARD", "VERSION:3.0"]
        
        # 名前（必須）
        if 'name' in contact_info:
            vcard_lines.append(f"FN:{contact_info['name']}")
            vcard_lines.append(f"N:{contact_info['name']};;;")
        
        # 電話番号
        if 'phone' in contact_info:
            vcard_lines.append(f"TEL:{contact_info['phone']}")
        
        # メールアドレス
        if 'email' in contact_info:
            vcard_lines.append(f"EMAIL:{contact_info['email']}")
        
        # 組織
        if 'organization' in contact_info:
            vcard_lines.append(f"ORG:{contact_info['organization']}")
        
        # 役職
        if 'title' in contact_info:
            vcard_lines.append(f"TITLE:{contact_info['title']}")
        
        # URL
        if 'url' in contact_info:
            vcard_lines.append(f"URL:{contact_info['url']}")
        
        vcard_lines.append("END:VCARD")
        return "\\n".join(vcard_lines)
    
    def prepare_data(self, data: str) -> str:
        """
        連絡先データを準備
        
        データ形式: 「名前,電話番号,メール,組織,役職」
        
        Args:
            data (str): カンマ区切りの連絡先データ
            
        Returns:
            str: vCard形式の連絡先データ
            
        Raises:
            ValueError: データ形式が不正な場合
        """
        try:
            parts = [part.strip() for part in data.split(',')]
            
            if len(parts) < 1 or not parts[0]:
                raise ValueError("名前は必須です")
            
            contact_info = {}
            
            # データの解析
            contact_info['name'] = parts[0]
            if len(parts) > 1 and parts[1]:
                contact_info['phone'] = parts[1]
            if len(parts) > 2 and parts[2]:
                contact_info['email'] = parts[2]
            if len(parts) > 3 and parts[3]:
                contact_info['organization'] = parts[3]
            if len(parts) > 4 and parts[4]:
                contact_info['title'] = parts[4]
            
            return self._format_vcard(contact_info)
            
        except (IndexError, ValueError) as e:
            raise ValueError(f"連絡先データの形式が不正です: {e}")


# ファクトリーパターンの実装（追加のOOP学習）
class QRCodeGeneratorFactory:
    """
    QRコード生成器のファクトリークラス
    
    OOP学習ポイント:
    - ファクトリーパターンの実装
    - 動的クラス選択
    - 拡張性の高い設計
    """
    
    _generators = {
        'text': TextQRCodeGenerator,
        'url': URLQRCodeGenerator,
        'wifi': WiFiQRCodeGenerator,
        'contact': ContactQRCodeGenerator,
    }
    
    @classmethod
    def create_generator(cls, generator_type: str, **kwargs) -> QRCodeGenerator:
        """
        指定されたタイプのQRコード生成器を作成
        
        Args:
            generator_type (str): 生成器のタイプ
            **kwargs: QRCodeGeneratorのコンストラクタ引数
            
        Returns:
            QRCodeGenerator: 指定されたタイプの生成器
            
        Raises:
            ValueError: サポートされていないタイプの場合
        """
        if generator_type not in cls._generators:
            raise ValueError(f"サポートされていない生成器タイプ: {generator_type}")
        
        generator_class = cls._generators[generator_type]
        return generator_class(**kwargs)
    
    @classmethod
    def get_supported_types(cls) -> list:
        """
        サポートされている生成器タイプの一覧を取得
        
        Returns:
            list: サポートされているタイプのリスト
        """
        return list(cls._generators.keys())


# 使用例とテスト用のコード
if __name__ == "__main__":
    print("=== QRコード生成器の継承クラステスト ===")
    
    # ファクトリーパターンのテスト
    print("\\n1. ファクトリーパターンのテスト")
    print(f"サポートされているタイプ: {QRCodeGeneratorFactory.get_supported_types()}")
    
    # テキストQRコード
    print("\\n2. テキストQRコード")
    text_gen = QRCodeGeneratorFactory.create_generator('text')
    print("テキストQRコード生成器作成成功")
    
    # URLQRコード
    print("\\n3. URLQRコード")
    url_gen = QRCodeGeneratorFactory.create_generator('url')
    test_url = "github.com/username/repository"
    try:
        prepared_url = url_gen.prepare_data(test_url)
        print(f"URL準備成功: {prepared_url}")
    except ValueError as e:
        print(f"URLエラー: {e}")
    
    # WiFiQRコード
    print("\\n4. WiFiQRコード")
    wifi_gen = QRCodeGeneratorFactory.create_generator('wifi')
    wifi_data = "MyNetwork,password123,WPA"
    try:
        prepared_wifi = wifi_gen.prepare_data(wifi_data)
        print(f"WiFiデータ準備成功: {prepared_wifi}")
    except ValueError as e:
        print(f"WiFiエラー: {e}")
    
    # 連絡先QRコード
    print("\\n5. 連絡先QRコード")
    contact_gen = QRCodeGeneratorFactory.create_generator('contact')
    contact_data = "山田太郎,090-1234-5678,yamada@example.com,株式会社サンプル,エンジニア"
    try:
        prepared_contact = contact_gen.prepare_data(contact_data)
        print(f"連絡先データ準備成功（最初の50文字）: {prepared_contact[:50]}...")
    except ValueError as e:
        print(f"連絡先エラー: {e}")
    
    print("\\n=== テスト完了 ===")