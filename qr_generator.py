"""
QRコード生成器の基底クラス

このモジュールは、Pythonのオブジェクト指向プログラミング（OOP）の
基本概念を学習するための基底クラスを提供します。

OOP概念:
- クラス設計: 責任の分離と再利用性
- カプセル化: プライベート属性とメソッド
- 抽象化: 共通インターフェースの定義
"""

import qrcode
from abc import ABC, abstractmethod
from io import BytesIO
from PIL import Image
from typing import Optional, Tuple


class QRCodeGenerator(ABC):
    """
    QRコード生成の基底クラス（抽象クラス）
    
    OOP学習ポイント:
    - 抽象クラス（ABC）の使用
    - カプセル化（プライベート属性）
    - 共通機能の定義
    """
    
    def __init__(self, 
                 version: int = 1, 
                 error_correction: int = qrcode.constants.ERROR_CORRECT_M,
                 box_size: int = 10, 
                 border: int = 4):
        """
        QRコード生成器の初期化
        
        Args:
            version (int): QRコードのバージョン（1-40）
            error_correction (int): エラー訂正レベル
            box_size (int): QRコードのボックスサイズ
            border (int): QRコードの境界線の幅
        """
        # プライベート属性（カプセル化）
        self._version = version
        self._error_correction = error_correction
        self._box_size = box_size
        self._border = border
        self._fill_color = 'black'
        self._back_color = 'white'
    
    # プロパティ（ゲッター）- カプセル化の実例
    @property
    def version(self) -> int:
        """QRコードのバージョンを取得"""
        return self._version
    
    @property
    def box_size(self) -> int:
        """ボックスサイズを取得"""
        return self._box_size
    
    @property
    def colors(self) -> Tuple[str, str]:
        """色設定を取得 (fill_color, back_color)"""
        return self._fill_color, self._back_color
    
    # セッター - カプセル化の実例
    def set_colors(self, fill_color: str = 'black', back_color: str = 'white') -> None:
        """
        QRコードの色を設定
        
        Args:
            fill_color (str): QRコードの前景色
            back_color (str): QRコードの背景色
        """
        self._fill_color = fill_color
        self._back_color = back_color
    
    def set_size(self, box_size: int) -> None:
        """
        QRコードのサイズを設定
        
        Args:
            box_size (int): ボックスサイズ
        """
        if box_size > 0:
            self._box_size = box_size
        else:
            raise ValueError("ボックスサイズは正の数である必要があります")
    
    @abstractmethod
    def prepare_data(self, data: str) -> str:
        """
        データを準備する抽象メソッド
        
        各サブクラスで具体的な実装を行う
        
        Args:
            data (str): 入力データ
            
        Returns:
            str: QRコード用に準備されたデータ
        """
        pass
    
    def _create_qr_instance(self) -> qrcode.QRCode:
        """
        QRCodeインスタンスを作成（プライベートメソッド）
        
        Returns:
            qrcode.QRCode: 設定済みのQRCodeインスタンス
        """
        return qrcode.QRCode(
            version=self._version,
            error_correction=self._error_correction,
            box_size=self._box_size,
            border=self._border,
        )
    
    def generate_qr_code(self, data: str) -> Image.Image:
        """
        QRコードを生成する
        
        Args:
            data (str): QRコードに埋め込むデータ
            
        Returns:
            Image.Image: 生成されたQRコード画像
            
        Raises:
            ValueError: データが空の場合
        """
        if not data.strip():
            raise ValueError("データが空です")
        
        # 抽象メソッドを呼び出し（ポリモーフィズム）
        prepared_data = self.prepare_data(data)
        
        # QRコード生成
        qr = self._create_qr_instance()
        qr.add_data(prepared_data)
        qr.make(fit=True)
        
        # 画像生成
        img = qr.make_image(
            fill_color=self._fill_color,
            back_color=self._back_color
        )
        
        return img
    
    def save_qr_code(self, data: str, filename: str) -> None:
        """
        QRコードを画像ファイルとして保存
        
        Args:
            data (str): QRコードに埋め込むデータ
            filename (str): 保存するファイル名
        """
        img = self.generate_qr_code(data)
        img.save(filename)
    
    def get_qr_code_bytes(self, data: str) -> bytes:
        """
        QRコードをバイトデータとして取得
        
        Args:
            data (str): QRコードに埋め込むデータ
            
        Returns:
            bytes: QRコード画像のバイトデータ
        """
        img = self.generate_qr_code(data)
        
        # バイトストリームに変換
        img_buffer = BytesIO()
        img.save(img_buffer, format='PNG')
        return img_buffer.getvalue()


class BasicQRCodeGenerator(QRCodeGenerator):
    """
    基本的なテキストQRコード生成器
    
    OOP学習ポイント:
    - 継承の実装
    - 抽象メソッドの具体的実装
    """
    
    def prepare_data(self, data: str) -> str:
        """
        基本的なテキストデータをそのまま返す
        
        Args:
            data (str): 入力テキスト
            
        Returns:
            str: そのままのテキストデータ
        """
        return data.strip()


# 使用例とテスト用のコード
if __name__ == "__main__":
    # 基本的な使用例
    generator = BasicQRCodeGenerator()
    
    # 色の設定
    generator.set_colors('blue', 'lightblue')
    
    # QRコード生成のテスト
    test_data = "Hello, World! OOPの学習中です。"
    img = generator.generate_qr_code(test_data)
    
    print(f"QRコード生成成功！")
    print(f"バージョン: {generator.version}")
    print(f"ボックスサイズ: {generator.box_size}")
    print(f"色設定: {generator.colors}")