# ポケモンGO：S2セル境界確認ツール（Python）

# 概要

ポケモンGOのジム位置編集や新規申請において、座標がどのS2セルID（L14, L17）に属するかを正確に確認するためのPythonツール。
GUIツールでは座標の直接入力ができず、手動クリックによる誤差（±10-20m程度）が発生する場合があるため、座標を直接入力して厳密にS2セルIDを計算する。

---

# プロジェクト構成

## pyproject.toml

```toml
[project]
name = "s2-cell-checker"
version = "0.1.0"
description = "Check S2 cell IDs for Pokemon GO gym locations"
requires-python = ">=3.11,<3.12"
dependencies = [
    "s2sphere>=0.2.5",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["."]
```

## check_s2_cell.py

```python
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
```

---

# 使い方

## セットアップ

```bash
# uvで依存関係をインストール
uv sync
```

## 実行

### デフォルト座標（大塚天祖神社付近）で確認

引数なしで実行すると、コード内で設定されたデフォルトの座標を確認します。

```bash
uv run python check_s2_cell.py
```

### 任意の座標を指定して確認

緯度と経度を引数（スペース区切り）で指定することで、任意の場所を確認できます。
コードを書き換える必要はありません。

```bash
# 構文: uv run python check_s2_cell.py <緯度> <経度>

# 例：東京タワー付近
uv run python check_s2_cell.py 35.658581 139.745433
```

---

# 期待される出力

```text
========================================
S2 Cell ID Checker
========================================
座標: 35.658581, 139.745433
----------------------------------------
L14 Cell ID (ジム昇格判定): 60188bb5
L17 Cell ID (配置判定)    : 60188bb54c
========================================
```

---

# GUI確認との比較

## GUIツール（igorgatis.github.io/ws2/）
**メリット：**
*   ブラウザだけで完結
*   視覚的にセル境界を確認できる

**デメリット：**
*   座標の直接入力ができない
*   手動クリックによる誤差（±10-20m）
*   再現性がない

## Pythonツール（このツール）
**メリット：**
*   座標を直接入力（誤差ゼロ）
*   再現可能な検証
*   L14とL17を同時に確認可能
*   コマンドライン引数で簡単に座標を変更可能

**デメリット：**
*   Python環境が必要
*   視覚的な地図表示はなし

---

# 技術的な補足

## S2 Geometryについて
Googleが開発した球面幾何学ライブラリ。地球表面を階層的なセルで分割する。

**ポケモンGOでの用途：**
*   **L13:** EXレイドジムの配置
*   **L14:** ジム昇格のルール（2/6/20個で1/2/3ジム）
*   **L17:** ポケストップ/ジムの配置（1セル1個まで）
*   **L20:** 天候の判定

## s2sphereライブラリ
PythonでS2 Geometryを扱うためのライブラリ。
*   緯度経度からセルIDへの変換
*   セルIDの階層操作（parent/child）
*   トークン形式での出力（16進数）
