import json
import os
import re
import hashlib
from datetime import datetime, timezone, timedelta
from urllib.parse import quote
import feedparser

# 日本時間のタイムゾーン
JST = timezone(timedelta(hours=9))

# 取得するRSSフィード（必要に応じて他のRSS URLを追加できます）
FEEDS = [
    {
        "category": "cafe",
        "source_label": "トレンド記事 (カフェ・グルメ)",
        "url": "https://news.google.com/rss/search?q=" + quote("話題 カフェ 新オープン グルメ") + "&hl=ja&gl=JP&ceid=JP:ja",
    },
    {
        "category": "hidden",
        "source_label": "トレンド記事 (絶景・穴場)",
        "url": "https://news.google.com/rss/search?q=" + quote("穴場 絶景 スポット 隠れ家") + "&hl=ja&gl=JP&ceid=JP:ja",
    },
]

# 都道府県名と代表座標（緯度, 経度）
PREFECTURES = {
    "北海道": (43.0642, 141.3469),
    "青森": (40.8244, 140.7400),
    "岩手": (39.7036, 141.1527),
    "宮城": (38.2688, 140.8721),
    "仙台": (38.2682, 140.8694),
    "秋田": (39.7186, 140.1024),
    "山形": (38.2404, 140.3633),
    "福島": (37.7503, 140.4676),
    "茨城": (36.3418, 140.4468),
    "栃木": (36.5657, 139.8836),
    "群馬": (36.3912, 139.0609),
    "埼玉": (35.8569, 139.6489),
    "千葉": (35.6047, 140.1233),
    "東京": (35.6895, 139.6917),
    "神奈川": (35.4478, 139.6425),
    "横浜": (35.4437, 139.6380),
    "鎌倉": (35.3192, 139.5467),
    "新潟": (37.9026, 139.0236),
    "富山": (36.6953, 137.2113),
    "石川": (36.5947, 136.6256),
    "金沢": (36.5613, 136.6562),
    "福井": (36.0652, 136.2219),
