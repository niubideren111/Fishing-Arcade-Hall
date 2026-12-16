<div align="center">
  <img src="docs/assets/img/hero-banner.webp" alt="Fishing Arcade Hall — Cocos2d-x + Python/Twisted fishing game" width="100%">
  <h1>Fishing Arcade Hall</h1>
  <p><b>Cocos2d-x 3.16 + JavaScript client｜Python 2.7 (Twisted) server｜Redis + MySQL｜Android APK｜Operations admin</b></p>
  <p>
    <img src="https://img.shields.io/badge/client-Cocos2d--x%203.16-blue?style=for-the-badge" alt="Cocos2d-x 3.16">
    <img src="https://img.shields.io/badge/server-Python%202.7%20%2B%20Twisted-green?style=for-the-badge" alt="Python 2.7 + Twisted">
    <img src="https://img.shields.io/badge/storage-Redis%20%2B%20MySQL-orange?style=for-the-badge" alt="Redis + MySQL">
    <img src="https://img.shields.io/badge/platform-Android-lightgrey?style=for-the-badge" alt="Android">
    <a href="COMMERCIAL-LICENSE.md"><img src="https://img.shields.io/badge/license-Commercial-red?style=for-the-badge" alt="Commercial license"></a>
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/"><img src="https://img.shields.io/badge/docs-online-0b9cd6?style=for-the-badge" alt="Documentation"></a>
  </p>
  <p>
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/">Documentation</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/features.html">Features</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/architecture.html">Architecture</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/deployment.html">Deployment</a> ·
    <a href="https://niubideren111.github.io/Fishing-Arcade-Hall/faq.html">FAQ</a>
  </p>
</div>

[简体中文](README.md) | [繁體中文](README.zh-TW.md) | **English**

## Overview

**Fishing Arcade Hall** is a fishing game project built with **Cocos2d-x 3.16 and JavaScript/SpiderMonkey** on the client, **Python 2.7 (Twisted)** on the server, and **Redis + MySQL 5.7** for storage. It includes three fishing rooms, cannon upgrades, skills, fish and boss spawns, real-time multiplayer, an Android client build and an operations admin.

> **Repository scope**
>
> This public repository provides selected server hotfix/event scripts, gameplay screenshots and project documentation for technical reference and evaluation. The complete Cocos2d-x client project, Python/Twisted server, operations admin, database, Android build and commercial delivery documentation are available under a separate commercial license. The public repository cannot run the complete project by itself.

## Documentation

| Page | Content |
| --- | --- |
| [Documentation home](https://niubideren111.github.io/Fishing-Arcade-Hall/) | Overview, technology stack, screenshots and repository scope |
| [Features](https://niubideren111.github.io/Fishing-Arcade-Hall/features.html) | Fishing gameplay, lobby systems and operations admin |
| [Architecture](https://niubideren111.github.io/Fishing-Arcade-Hall/architecture.html) | Client/server/data layers, protocols and directory structure |
| [Deployment](https://niubideren111.github.io/Fishing-Arcade-Hall/deployment.html) | Server, Android client build, admin and IP configuration |
| [FAQ](https://niubideren111.github.io/Fishing-Arcade-Hall/faq.html) | Repository scope, licensing, builds and contact |

The main documentation is in Simplified Chinese; this README summarizes the project for English readers.

## Complete commercial edition

- Three fishing rooms: Starter Beach, Deep Sea Behemoth and Ghost Captain
- Cannon upgrades, cannon switching and multiplier changes
- Freeze, lock, auto-fire, nuclear bomb and laser skills
- Fish waves, bosses and special fish; real-time settlement and item/diamond drops
- Multiplayer tables, seat waiting, chat and emotes
- Lobby: guest/account login, user agreement, daily sign-in, missions, leaderboards, inventory, friends, chat and announcements
- Operations admin: dashboard, user management, retention analysis, fish parameters, roles/permissions and audit logs
- Android APK build with Cocos2d-x 3.16 + JavaScript

## Technology stack

| Layer | Technology |
| --- | --- |
| Client | Cocos2d-x 3.16 + JavaScript (SpiderMonkey binding) + Cocos Studio 2.1 |
| Server | Python 2.7 (PyPy 2.5 recommended) + Twisted |
| Storage | Redis (multi-instance sharding) + MySQL 5.7 |
| Communication | HTTP for login/gateway + custom TCP for the game |
| Admin | Python + Twisted + Vue2 + EasyUI |
| Build | Android NDK r10e + Ant + JDK 8 |

## Public repository contents

The current public repository contains selected server hotfix/event scripts such as `friendInviteFix.py`, `gunChange.py`, `match.py`, `score.py`, `table.py`, `storm.py` and `sdrw.py`, their `hotfix/` counterparts, gameplay screenshots and the documentation site.

The complete commercial edition additionally contains the `client/`, `server/`, `webmgr/`, `opsadmin/` and `database/` directories.

## License and contact

This is **commercial source code, not an open-source project**. Public content is for personal study, technical research and evaluation only. Commercial operation, redistribution, white-label publishing or derivative commercial products require prior written permission.

- [Commercial license](COMMERCIAL-LICENSE.md)
- [Copyright and usage terms](LICENSE)
- Telegram: [@fox_lovemyself](https://t.me/fox_lovemyself)
- Email: <zyue02561@gmail.com>
- GitHub Issues: [niubideren111/Fishing-Arcade-Hall](https://github.com/niubideren111/Fishing-Arcade-Hall/issues)

Before commercial deployment, verify applicable local laws and regulations for games, payments, virtual assets, advertising, minors and data protection.

---

<p align="center">⭐ If this project helps you, please consider starring the repository.</p>
