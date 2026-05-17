# 1. Logistica 模组介绍 / Introduction

Logistica 是一个物品运输、分销和存储的 Luanti 模组。
Logistica is an item transport, distribution, and storage mod for Minetest. It is available for download [here](https://content.minetest.net/packages/ZenonSeth/logistica/).

![logo_1](images/logo.png)

本模组的核心原则是：除非有需求，否则任何物品都不会移动。
The main principle behind this mod is that no item moves unless it is requested somewhere.

本模组还提供可升级的大容量存储、访问点以集中访问所有存储，以及无线访问面板以远程访问访问点。
The mod also provides upgradable mass-storage, an Access Point for central access to all storage, and a Wireless Access Pad to remotely access and Access Point.

---

# 2. 文档目录 / Table of Contents

| 章节 / Section | 内容说明 / Description | 适合场景 / Use Case |
| :--- | :--- | :--- |
| **[基础材料 / Craft Items](基础材料.md)** | 银晶体及其衍生物、光子化器、天线等基础合成材料 | 了解合成表与核心组件属性 |
| **[有线网络 / Wired Network](有线网络.md)** | 控制器、访问点、各类线缆、超空间工具 | 搭建基础物流骨干网络 |
| **[无线网络 / Wireless Network](无线网络.md)** | 无线访问板、中继器、发射器与接收器 | 远程访问存储与跨区域连接 |
| **[液体存储 / Liquid Storage](存储-液体.md)** | 储罐、泵、桶装填充/清空器 | 自动化流体管理与运输 |
| **[固体存储 / Solid Storage](存储-固体.md)** | 导入器、插入器、大容量存储、工具箱 | 自动化物品吞吐与集中仓储 |
| **[工具节点 / Utility Nodes](工具节点.md)** | 真空箱、熔岩炉、燃料器、圆石生成器、垃圾桶 | 功能性辅助设施与自动化优化 |
| **[自动合成 / Autocrafting](自动合成.md)** | 合成供应商与自动合成器 | 实现按需生产与复杂加工链 |
| **[更新日志 / Change Log](Z.-Change-Log.md)** | 模组版本迭代历史 | 了解新特性与修复内容 |

---

# 3. Logistica 模组攻略 / Guide

## 3.1. 游戏内指南 / In-Game Guidebook

游戏内指南可用，包含与本 wiki 大部分相同的信息。
An in-game guidebook is available that contains much of the same information as this wiki.

制作它需要 2 个「银沙」（或普通的「MCL」沙子）和 1 张「纸」，排列如下：
To craft it you need 2 `Silver Sand` (or regular `Sand` if playing MCL) and 1 `Paper` arranged like so:

![guidebook](images/guidebook.png){: width="30%" }

## 3.2. 阅读 Wiki / Reading the Wiki

要开始使用，请参阅侧边栏——第一步在[入门指南](入门-熔岩熔炉)页面。
To get started see the side bar - the first step are in the [Getting Started](https://github.com/ZenonSeth/logistica/wiki/Getting-Started:-The-Lava-Furnace) page.

### 如果使用 Mineclone2/Mineclonia / Note if using Mineclone2/Mineclonia
本指南以 `minetest_game` 为蓝本编写，但 Logistica 也支持 `Mineclone2` 和 `Mineclonia`（在本指南中统称为 MCL）。
This guide was written with `minetest_game` in mind, but Logistica also supports `Mineclone2` and `Mineclonia` (referred to collectively as MCL in this guide).

指南中显示的某些配方在玩 MCL 时可能有所不同。一般来说替代品尽可能接近——例如用「沙子」代替「银沙」，用「红石」代替「Mese」。有关确切信息，请参阅游戏内置的合成指南，或「熔岩熔炉」的合成指南了解熔岩炉特有的配方。
Some recipes shown in the guide may differ when playing MCL. Generally the substitutes are the closest possible equivalent - e.g. `Sand` instead of `Silver sand` and `Redstone` instead of `Mese`. For exact information refer to your game's built-in crafting guide, or the crafting guide of the `Lava Furnace` for lava furnace specific recipes.

![summary](images/summary.png)
