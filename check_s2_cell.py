#!/usr/bin/env python3
"""S2セルIDチェッカー：指定座標のS2セルID（L14, L17）を確認"""

import argparse
from s2sphere import LatLng, CellId


def get_s2_cell_id(lat: float, lng: float, level: int = 14) -> str:
    """
    緯度経度からS2セルIDを取得
    
    Args:
        lat: 緯度
        lng: 経度
        level: S2セルレベル（デフォルト14）
    
    Returns:
        16進数のセルIDトークン
    """
    latlng = LatLng.from_degrees(lat, lng)
    cell_id = CellId.from_lat_lng(latlng)
    # 指定レベルのセルIDに変換
    cell_id_at_level = cell_id.parent(level)
    # 16進数トークンとして出力（Wayfarerツールと同じ形式）
    return cell_id_at_level.to_token()


def main():
    """メイン処理：指定座標のセルIDを表示"""
    parser = argparse.ArgumentParser(description="指定座標のS2セルIDを確認します")
    parser.add_argument("lat", type=float, nargs="?", default=35.730293, help="緯度 (default: 35.730293)")
    parser.add_argument("lng", type=float, nargs="?", default=139.727892, help="経度 (default: 139.727892)")
    
    args = parser.parse_args()
    lat = args.lat
    lng = args.lng
    
    # セルIDを取得
    cell_id_l14 = get_s2_cell_id(lat, lng, level=14)
    cell_id_l17 = get_s2_cell_id(lat, lng, level=17)
    
    # 結果表示
    print("=" * 40)
    print("S2 Cell ID Checker")
    print("=" * 40)
    print(f"座標: {lat}, {lng}")
    print("-" * 40)
    print(f"L14 Cell ID (ジム昇格判定): {cell_id_l14}")
    print(f"L17 Cell ID (配置判定)    : {cell_id_l17}")
    print("=" * 40)


if __name__ == "__main__":
    main()