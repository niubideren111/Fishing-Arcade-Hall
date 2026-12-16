<div align="center">
  <img src="docs/assets/img/hero-banner.webp" alt="捕魚遊戲大廳 · Fishing Arcade Hall — Cocos2d-x + Python/Twisted" width="100%">
  <h1>捕魚遊戲大廳 · Fishing Arcade Hall</h1>
  <p><b>Cocos2d-x 3.16 + JavaScript 客戶端｜Python 2.7（Twisted）服務端｜Redis + MySQL｜Android APK｜運營後臺</b></p>
  <p>
    <img src="https://img.shields.io/badge/client-Cocos2d--x%203.16-blue?style=for-the-badge" alt="Cocos2d-x 3.16">
    <img src="https://img.shields.io/badge/server-Python%202.7%20%2B%20Twisted-green?style=for-the-badge" alt="Python 2.7 + Twisted">
    <img src="https://img.shields.io/badge/storage-Redis%20%2B%20MySQL-orange?style=for-the-badge" alt="Redis + MySQL">
    <img src="https://img.shields.io/badge/platform-Android-lightgrey?style=for-the-badge" alt="Android">
    <a href="COMMERCIAL-LICENSE.md"><img src="https://img.shields.io/badge/license-Commercial-red?style=for-the-badge" alt="商業授權"></a>
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/"><img src="https://img.shields.io/badge/docs-online-0b9cd6?style=for-the-badge" alt="線上文件"></a>
  </p>
  <p>
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/">線上文件</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/features.html">功能與系統</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/architecture.html">架構與目錄</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/deployment.html">部署指南</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/faq.html">常見問題</a>
  </p>
  <p>
    <a href="https://github.com/niubideren111/Fishing-Arcade-Hall/stargazers"><img src="https://img.shields.io/github/stars/niubideren111/Fishing-Arcade-Hall?style=for-the-badge" alt="GitHub stars"></a>
    <a href="https://github.com/niubideren111/Fishing-Arcade-Hall/network/members"><img src="https://img.shields.io/github/forks/niubideren111/Fishing-Arcade-Hall?style=for-the-badge" alt="GitHub forks"></a>
    <a href="https://github.com/niubideren111/Fishing-Arcade-Hall/issues"><img src="https://img.shields.io/github/issues/niubideren111/Fishing-Arcade-Hall?style=for-the-badge" alt="GitHub issues"></a>
  </p>
</div>

[简体中文](README.md) | **繁體中文** | [English](README.en.md)

**相關搜尋：** 捕魚遊戲大廳 · 捕魚遊戲原始碼 · Fishing Arcade Hall · Cocos2d-x 捕魚 · Python Twisted 遊戲服務端 · Android 捕魚遊戲 · Redis 遊戲服務端 · 遊戲大廳原始碼

## 專案簡介

**Fishing Arcade Hall（捕魚遊戲大廳）** 是一套由 Cocos2d-x 3.16 客戶端、Python 2.7（Twisted）服務端、Redis + MySQL 資料層和運營後臺組成的捕魚遊戲專案。客戶端使用 JavaScript（SpiderMonkey 繫結）與 Cocos Studio 2.1 介面，服務端使用 Twisted 非同步框架和自定義 TCP 長連線，支援 Android APK 構建。

**English overview:** Fishing Arcade Hall is a Cocos2d-x 3.16 + Python 2.7 (Twisted) fishing game project with Redis/MySQL storage, an Android client build and an operations admin. This repository documents the architecture, deployment and commercial licensing scope.

> **倉庫範圍說明（請先讀）**
>
> 當前公開倉庫提供服務端熱更/活動指令碼示例、遊戲截圖和專案文件，用於技術展示、架構參考與專案評估。完整的 Cocos2d-x 客戶端、Python/Twisted 服務端、運營後臺、資料庫、Android 構建與商業交付文件屬於商業授權範圍；公開倉庫不能單獨執行完整專案。

## 線上文件

| 頁面 | 內容 |
| --- | --- |
| [文件首頁](https://niubideren111.github.io/Fishing-Arcade-Hall/) | 專案概覽、技術棧、截圖與倉庫範圍 |
| [功能與系統](https://niubideren111.github.io/Fishing-Arcade-Hall/features.html) | 捕魚玩法、大廳系統與運營後臺 |
| [架構與目錄](https://niubideren111.github.io/Fishing-Arcade-Hall/architecture.html) | 客戶端/服務端/資料層、協議與目錄結構 |
| [部署指南](https://niubideren111.github.io/Fishing-Arcade-Hall/deployment.html) | 服務端、Android 客戶端、後臺與 IP 配置 |
| [常見問題](https://niubideren111.github.io/Fishing-Arcade-Hall/faq.html) | 倉庫範圍、商業授權、構建與聯絡 |

> 文件站透過 GitHub Pages 釋出；如果文件站暫時不可訪問，也可以直接檢視倉庫中的 [`docs/`](docs/) 靜態檔案。

## 功能與模組（完整商業版本）

### 捕魚玩法

- 三個魚場：新手海灘、深海巨獸、幽靈船長
- 炮臺升級、換炮與倍率切換
- 冰凍、鎖定、自動開炮、核彈、鐳射等技能
- 魚群重新整理、BOSS、魚潮、特殊魚
- 實時結算、鑽石/道具掉落、新手任務推進
- 多人同桌、席位等待、聊天、表情

### 大廳系統

- 遊客登入、賬號登入、使用者協議
- 每日簽到、新手任務、每日任務、成長任務
- 排行榜（財富榜/經驗榜/魅力榜）
- 倉庫（道具、技能、贈送）
- 好友、聊天、公告、跑馬燈

### 運營後臺

- 資料看板：線上人數、註冊使用者、今日新增
- 使用者管理：玩家列表、搜尋、改金幣/改鑽石
- 留存分析：次日/3日/7日/15日留存
- 魚兒引數：魚種血量、倍率線上調整
- 許可權管理：管理員、角色區分
- 操作日誌、配置管理、執行日誌、hotfix 熱更

## 技術棧

| 層 | 技術 |
| --- | --- |
| 客戶端 | Cocos2d-x 3.16 + JavaScript（SpiderMonkey 繫結）+ Cocos Studio 2.1（csb 介面） |
| 服務端 | Python 2.7（PyPy 2.5 推薦）+ Twisted 非同步框架 |
| 儲存 | Redis（多例項分片）+ MySQL 5.7 |
| 通訊 | HTTP（登入/閘道器）+ 自定義 TCP 長連線（遊戲） |
| 後臺 | Python + Twisted + Vue2 + EasyUI |
| 構建 | Android NDK r10e + Ant + JDK 8 |

## 當前公開倉庫內容

| 路徑/檔案 | 說明 |
| --- | --- |
| `README.md` | 專案介紹、技術棧、部署入口和授權說明 |
| `docs/` | GitHub Pages 文件站、專案截圖與 SEO 資源 |
| 根目錄 Python 指令碼 | 服務端熱更/活動指令碼示例，如 `friendInviteFix.py`、`gunChange.py`、`match.py`、`score.py`、`table.py`、`storm.py`、`sdrw.py` |
| `hotfix/` | 部分熱更指令碼的對應副本 |

完整商業版本額外包含：

```text
Fishing Arcade Hall（完整商業版本）
├── client/                     Cocos2d-x 客戶端工程
│   └── Client/trunk/
│       ├── games/fish/         JS 業務程式碼、資源與配置表
│       └── frameworks/         引擎與 Android 工程
├── server/                     服務端
│   ├── config_online/          運營配置（JSON）
│   ├── freetime/               服務框架
│   ├── game-hall/              大廳邏輯
│   ├── game-fish/              捕魚邏輯
│   └── run/                    執行目錄
├── webmgr/                     原運營後臺（配置管理 + 日誌）
├── opsadmin/                   資料看板後臺
├── database/                   資料庫備份
└── docs/                       部署文件與專案文件
```

## 產品截圖

<table>
  <tr>
    <td><img src="docs/assets/screenshots/fishing-arcade-hall-gameplay-1.webp" alt="捕魚遊戲大廳多人捕魚戰鬥畫面" width="380"></td>
    <td><img src="docs/assets/screenshots/fishing-arcade-hall-gameplay-2.webp" alt="捕魚遊戲大廳炮臺與魚群實時戰鬥畫面" width="380"></td>
  </tr>
  <tr>
    <td><img src="docs/assets/screenshots/fishing-arcade-hall-gameplay-3.webp" alt="捕魚遊戲大廳BOSS魚與實時結算畫面" width="380"></td>
    <td><img src="docs/assets/screenshots/fishing-arcade-hall-gameplay-4.webp" alt="捕魚遊戲大廳鑽石掉落與技能提示" width="380"></td>
  </tr>
  <tr>
    <td><img src="docs/assets/screenshots/fishing-arcade-hall-gameplay-enter.webp" alt="捕魚遊戲大廳進入漁場與操作提示" width="380"></td>
  </tr>
</table>

## 快速開始（完整商業版本）

以下內容為完整商業版本的部署概覽；公開倉庫只提供服務端指令碼示例與文件，不能單獨啟動完整專案。

### 服務端（Linux）

```bash
# 1. 安裝 PyPy 2.5 + 依賴
/opt/pypy/bin/pypy -m pip install twisted pymysql redis python-dateutil \
    msgpack ujson cffi psutil six txaio autobahn

# 2. 啟動 Redis 例項
mkdir -p /home/zhangxq/redis && chmod 777 /home/zhangxq/redis
for i in 0 1 2 3 4 5 6 7; do
  redis-server --port 0 --unixsocket /home/zhangxq/redis/redis$i.sock \
    --unixsocketperm 777 --daemonize yes --save '' --appendonly no
done

# 3. 匯入資料庫
tar xzf database/db_dump.tar.gz
for f in db_dump/*.sql; do mysql -uroot -p < $f; done

# 4. 載入配置並啟動
redis-cli set 'freetime:server' "$(cat run/out.server.json)"
cd run && bash bin/script/start_auto.sh
```

### 客戶端（Windows）

```bat
subst R: "路徑\client\Client\trunk"
:: 同步資源到 assets（詳見部署文件）
set NDK_ROOT=D:\android-ndk-r10e
R:\frameworks\runtime-src\proj.android> %NDK_ROOT%\ndk-build.cmd -j4
R:\frameworks\runtime-src\proj.android> ant debug
:: 輸出 bin\fish-debug.apk
```

### 運營後臺

```bash
pypy opsadmin/opsadmin.py    # 訪問 http://IP:8002/
```

首次登入後請立即修改預設管理員口令。

## 修改伺服器地址

| 位置 | 檔案 | 修改內容 |
| --- | --- | --- |
| 客戶端 | `games/fish/server.json` | `srv_url` 改為 `http://你的IP:9010/` |
| 服務端 | `run/out.server.json` | 所有 `ip` 欄位改為你的 IP |

客戶端連線遊戲服的 TCP 地址由服務端 `/door/getconn` 返回，兩邊必須一致。

## 授權與合作

本專案為**商業原始碼，非開源專案**。公開倉庫內容僅用於個人學習、技術研究與專案評估，未經書面授權不得用於商業運營、二次分發、換皮釋出或衍生商業產品；完整商業版本需另行授權交付。

- 商業授權說明：[COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)
- 版權與使用限制：[LICENSE](LICENSE)
- Telegram：[@fox_lovemyself](https://t.me/fox_lovemyself)
- Email：<zyue02561@gmail.com>
- 問題反饋：[GitHub Issues](https://github.com/niubideren111/Fishing-Arcade-Hall/issues)

商業部署前，請自行確認所在國家或地區對遊戲、支付、虛擬資產、廣告、未成年人保護與資料合規的法律法規要求。

---

<p align="center">⭐ 如果這個專案對你有幫助，歡迎 Star</p>
