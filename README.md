<div align="center">
  <img src="docs/assets/img/hero-banner.webp" alt="捕鱼游戏大厅 · Fishing Arcade Hall — Cocos2d-x + Python/Twisted" width="100%">
  <h1>捕鱼游戏大厅 · Fishing Arcade Hall</h1>
  <p><b>Cocos2d-x 3.16 + JavaScript 客户端｜Python 2.7（Twisted）服务端｜Redis + MySQL｜Android APK｜运营后台</b></p>
  <p>
    <img src="https://img.shields.io/badge/client-Cocos2d--x%203.16-blue?style=for-the-badge" alt="Cocos2d-x 3.16">
    <img src="https://img.shields.io/badge/server-Python%202.7%20%2B%20Twisted-green?style=for-the-badge" alt="Python 2.7 + Twisted">
    <img src="https://img.shields.io/badge/storage-Redis%20%2B%20MySQL-orange?style=for-the-badge" alt="Redis + MySQL">
    <img src="https://img.shields.io/badge/platform-Android-lightgrey?style=for-the-badge" alt="Android">
    <a href="COMMERCIAL-LICENSE.md"><img src="https://img.shields.io/badge/license-Commercial-red?style=for-the-badge" alt="商业授权"></a>
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/"><img src="https://img.shields.io/badge/docs-online-0b9cd6?style=for-the-badge" alt="在线文档"></a>
  </p>
  <p>
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/">在线文档</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/features.html">功能与系统</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/architecture.html">架构与目录</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/deployment.html">部署指南</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/faq.html">常见问题</a>
  </p>
  <p>
    <a href="https://github.com/niubideren111/Fishing-Arcade-Hall/stargazers"><img src="https://img.shields.io/github/stars/niubideren111/Fishing-Arcade-Hall?style=for-the-badge" alt="GitHub stars"></a>
    <a href="https://github.com/niubideren111/Fishing-Arcade-Hall/network/members"><img src="https://img.shields.io/github/forks/niubideren111/Fishing-Arcade-Hall?style=for-the-badge" alt="GitHub forks"></a>
    <a href="https://github.com/niubideren111/Fishing-Arcade-Hall/issues"><img src="https://img.shields.io/github/issues/niubideren111/Fishing-Arcade-Hall?style=for-the-badge" alt="GitHub issues"></a>
  </p>
</div>

**简体中文** | [繁體中文](README.zh-TW.md) | [English](README.en.md)

**相关搜索：** 捕鱼游戏大厅 · 捕鱼游戏源码 · Fishing Arcade Hall · Cocos2d-x 捕鱼 · Python Twisted 游戏服务端 · Android 捕鱼游戏 · Redis 游戏服务端 · 游戏大厅源码

## 项目简介

**Fishing Arcade Hall（捕鱼游戏大厅）** 是一套由 Cocos2d-x 3.16 客户端、Python 2.7（Twisted）服务端、Redis + MySQL 数据层和运营后台组成的捕鱼游戏项目。客户端使用 JavaScript（SpiderMonkey 绑定）与 Cocos Studio 2.1 界面，服务端使用 Twisted 异步框架和自定义 TCP 长连接，支持 Android APK 构建。

**English overview:** Fishing Arcade Hall is a Cocos2d-x 3.16 + Python 2.7 (Twisted) fishing game project with Redis/MySQL storage, an Android client build and an operations admin. This repository documents the architecture, deployment and commercial licensing scope.

---

## 游戏截图

| ![大厅](docs/screenshots/1111.png) | ![活动](docs/screenshots/2222.png) | ![仓库](docs/screenshots/3333.png) |
![小游戏](docs/screenshots/4444.png) | ![月卡](docs/screenshots/5555.png) | ![渔场](docs/screenshots/6666.png) |
![充值](docs/screenshots/7777.png) | ![渔场](docs/screenshots/8888.png) |
![渔场](docs/screenshots/99999.png) | ![渔场](docs/screenshots/101010..png) | ![后台](docs/screenshots/1111111.png) 
---

## 功能清单
## 在线文档

| 页面 | 内容 |
| --- | --- |
| [文档首页](https://niubideren111.github.io/Fishing-Arcade-Hall/) | 项目概览、技术栈、截图与仓库范围 |
| [功能与系统](https://niubideren111.github.io/Fishing-Arcade-Hall/features.html) | 捕鱼玩法、大厅系统与运营后台 |
| [架构与目录](https://niubideren111.github.io/Fishing-Arcade-Hall/architecture.html) | 客户端/服务端/数据层、协议与目录结构 |
| [部署指南](https://niubideren111.github.io/Fishing-Arcade-Hall/deployment.html) | 服务端、Android 客户端、后台与 IP 配置 |
| [常见问题](https://niubideren111.github.io/Fishing-Arcade-Hall/faq.html) | 仓库范围、商业授权、构建与联系 |

> 文档站通过 GitHub Pages 发布；如果文档站暂时不可访问，也可以直接查看仓库中的 [`docs/`](docs/) 静态文件。

### 捕鱼玩法
- 三个独立鱼场：**新手海滩**（1倍炮）、**深海巨兽**（30倍炮）、**幽灵船长**（300倍炮）
- 炮台升级、换炮、倍率切换
- 冰冻、锁定、自动开炮、核弹、激光等技能道具
- 鱼群刷新、BOSS、鱼潮、特殊鱼（黄金鱼、年兽）
- 实时结算、掉落钻石/道具、新手任务推进
- 多人同桌、席位等待、聊天、表情

### 街机小游戏（4 个）
- **大丰收**（水果机）：8 种水果押注、彩池、开奖动画、历史记录
- **欢乐小丑**：转盘抽奖
- **红黑大战**：红黑押注、奖池
- **水浒传**：水浒主题押注

### 大厅系统
- 游客登录 / 账号登录 / 用户协议
- 商城（买金币 7 档、买钻石 8 档）
- 商城（话费卡、京东卡等，勋章）
- VIP 系统、贵族月卡
- 每日签到、本月签到日历
- 新手任务、每日任务、成长任务
- 排行榜（财富榜/经验榜/魅力榜）
- 仓库（道具、技能、赠送）
- 社交（好友列表/申请/消息、一键点赞、添加好友、邀请奖励）
- 活动中心（邀请奖励、每日任务、土豪发红包、成长大礼包）
- 游戏大厅（四个小游戏入口）
- 聊天系统、跑马灯、公告、红包

### 运营后台
- **数据看板**：在线人数、注册用户、今日新增、金币/钻石总量、充值笔数与总额
- **用户管理**：玩家列表、搜索、**改金币/改钻石**
- **留存分析**：次日/3日/7日/15日留存率
- **鱼儿参数**：鱼种血量、倍率在线调整
- **输赢控制**：单玩家 win/lose 模式 + 时长，控制命中率
- **权限管理**：管理员增删、角色区分
- **操作日志**：所有后台操作留痕
- 配置管理、运行日志、hotfix 热更（原 webmgr）

---

## 技术栈

| 层 | 技术 |
|---|---|
| 客户端 | Cocos2d-x 3.16 + JavaScript（SpiderMonkey 绑定）、Cocos Studio 2.1（csb 界面） |
| 服务端 | Python 2.7（PyPy 2.5 推荐）+ Twisted 异步框架 |
| 存储 | Redis（21 个实例分片）+ MySQL 5.7 |
| 通信 | HTTP（登录/网关）+ 自定义 TCP 长连接（游戏） |
| 后台 | Python + Twisted + Vue2 + EasyUI |
| 构建 | Android NDK r10e + Ant + JDK 8 |

---

## 项目结构

```
├── client/                    客户端（Cocos2d-x 工程，可直接打 APK）
│   └── Client/trunk/
│       ├── games/fish/        JS 业务代码 + 资源 + 配置表
│       └── frameworks/        引擎 + Android 工程
├── server/                    服务端
│   ├── config_online/         全部运营配置（JSON）
│   ├── freetime/              服务框架
│   ├── game-hall/             大厅逻辑
│   ├── game-fish/             捕鱼逻辑
│   ├── game-fruit/            大丰收
│   ├── game-clown/            欢乐小丑
│   ├── game-redblack/         红黑大战
│   ├── game-shuihu/           水浒传
│   └── run/                   运行目录
├── webmgr/                    原运营后台（配置管理 + 日志）
├── opsadmin/                  数据看板后台（新做）
├── database/                  数据库备份
└── docs/                      部署文档
```

---

## 快速开始

### 服务端（Linux）

```bash
# 1. 装 PyPy 2.5 + 依赖
/opt/pypy/bin/pypy -m pip install twisted pymysql redis python-dateutil \
    msgpack ujson cffi psutil six txaio autobahn

# 2. 起 Redis（含 unix socket 实例，捕鱼必需）
mkdir -p /home/zhangxq/redis && chmod 777 /home/zhangxq/redis
for i in 0 1 2 3 4 5 6 7; do
  redis-server --port 0 --unixsocket /home/zhangxq/redis/redis$i.sock \
    --unixsocketperm 777 --daemonize yes --save '' --appendonly no
done

# 3. 导入数据库
tar xzf database/db_dump.tar.gz
for f in db_dump/*.sql; do mysql -uroot -p < $f; done

# 4. 载入配置并启动
redis-cli set 'freetime:server' "$(cat run/out.server.json)"
cd run && bash bin/script/start_auto.sh

# 5. 验证
curl 'http://127.0.0.1:9010/door/getconn?clientId=Android_3.86_tyGuest%2Cuc.uc.0-hall28.uc.bydzz&token=t&userId=10086&code=abc'
# 期望返回 {"code":0,"ip":"...","port":9012}
```

### 客户端（Windows）

```bat
subst R: "路径\client\Client\trunk"
:: 同步资源到 assets（详见文档）
:: NDK 编译
set NDK_ROOT=D:\android-ndk-r10e
R:\frameworks\runtime-src\proj.android> %NDK_ROOT%\ndk-build.cmd -j4
:: ant 打包
R:\frameworks\runtime-src\proj.android> ant debug
:: 输出 bin\fish-debug.apk
```

### 运营后台

```bash
pypy opsadmin/opsadmin.py     # 访问 http://IP:8002/  默认 admin/admin123
```

---

## 改 IP（换服务器地址）

| 位置 | 文件 | 改什么 |
|---|---|---|
| 客户端 | `games/fish/server.json` | `srv_url` 改成 `http://你的IP:9010/` |
| 服务端 | `run/out.server.json` | 所有 `ip` 字段改成你的 IP |

> 客户端连游戏服的 TCP 地址由服务端 `/door/getconn` 返回，两边必须一致。

---

## 文档

| 文档 | 内容 |
|---|---|
| `docs/01_服务器编译与部署说明.md` | 源码组成、环境、编译、内网/外网部署、常见问题 |
| `docs/02_后台编译与部署说明.md` | 后台源码、编译、部署、登录 |
| `docs/03_客户端源码说明.md` | 运行环境、打 APK 五步、改 IP、改图文资源 |


---

## 联系


TG：@fox_lovemyself

邮箱：zyue02561@gmail.com


---

<p align="center">⭐ 如果这个项目对你有帮助，欢迎 Star</p>
