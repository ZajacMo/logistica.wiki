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
| **[基础材料 / Craft Items](基础材料)** | 银晶体及其衍生物、光子化器、天线等基础合成材料 | 了解合成表与核心组件属性 |
| **[有线网络 / Wired Network](有线网络)** | 控制器、访问点、各类线缆、超空间工具 | 搭建基础物流骨干网络 |
| **[无线网络 / Wireless Network](无线网络)** | 无线访问板、中继器、发射器与接收器 | 远程访问存储与跨区域连接 |
| **[液体存储 / Liquid Storage](存储-液体)** | 储罐、泵、桶装填充/清空器 | 自动化流体管理与运输 |
| **[固体存储 / Solid Storage](存储-固体)** | 导入器、插入器、大容量存储、工具箱 | 自动化物品吞吐与集中仓储 |
| **[工具节点 / Utility Nodes](工具节点)** | 真空箱、熔岩炉、燃料器、圆石生成器、垃圾桶 | 功能性辅助设施与自动化优化 |
| **[自动合成 / Autocrafting](自动合成)** | 合成供应商与自动合成器 | 实现按需生产与复杂加工链 |
| **[更新日志 / Change Log](更新日志)** | 模组版本迭代历史 | 了解新特性与修复内容 |

---

# 3. 物流进阶路线 / Progression Roadmap

> 本指南将物流系统的构建分为六个关键阶段，帮助你从零开始建立全自动工业基地。
> This guide breaks down the construction of your logistics system into six key phases to help you build a fully automated industrial base from scratch.

### 阶段一：工业黎明 - 材料基础 / Phase 1: Material Foundation
*   **核心目标 / Goal**：建造 **[熔岩熔炉 (Lava Furnace)](工具节点#lava-furnace)**。
*   **关键产出 / Key Output**：使用熔岩、银沙与冰/雪生产 **[银晶体 (Silverin Crystal)](基础材料#a-银晶体silverin-crystal)**。
*   **提示 / Tip**：银晶体是一切物流机器的基石。

### 阶段二：网络雏形 - 骨干搭建 / Phase 2: Building the Network
*   **核心目标 / Goal**：制作 **[网络控制器 (Controller)](有线网络#a-控制器controller)** 与 **[光缆 (Optic Cable)](有线网络#c-光缆optic-cable)**。
*   **关键操作 / Action**：通过线缆将控制器与第一个机器连接，激活物流网络。
*   **提示 / Tip**：线缆不可跨越两个不同的网络，否则会烧毁。

### 阶段三：物资整合 - 集中仓储 / Phase 3: Centralized Storage
*   **核心目标 / Goal**：建造 **[大容量存储 (Mass Storage)](存储-固体#c-大容量存储mass-storage)** 与 **[访问点 (Access Point)](有线网络#b-访问点access-point)**。
*   **关键功能 / Function**：将杂乱的箱子物资整合进网络，通过访问点一键存取与搜索。
*   **提示 / Tip**：大容量存储可升级，单格最高容纳 5120 个物品。

### 阶段四：自动化初探 - 物流吞吐 / Phase 4: Logistic Automation
*   **核心目标 / Goal**：使用 **[网络导入器 (Importer)](存储-固体#a-网络导入器network-importer)** 与 **[请求插入器 (Inserter)](存储-固体#b-请求插入器request-inserter)**。
*   **关键操作 / Action**：从熔炉、自动矿机中提取产物，并按需向生产线供应原材料。
*   **提示 / Tip**：导入器优先级：请求器 > 仓储 > 供应箱 > 垃圾桶。

### 阶段五：远程与流体 - 体系完善 / Phase 5: Wireless & Advanced Fluids
*   **核心目标 / Goal**：制作 **[无线访问板 (WAP)](无线网络#a-无线访问板wireless-access-pad)** 与 **[储罐 (Reservoirs)](存储-液体#a-储罐reservoirs)**。
*   **关键功能 / Function**：随时随地访问仓库；建立自动化的泵送系统管理岩浆与水源。
*   **提示 / Tip**：WAP 需要在 **[无线中继器](无线网络#b-无线中继器wireless-upgrader)** 中升级以增加访问距离。

### 阶段六：终极工业 - 自动合成 / Phase 6: Full Autonomy
*   **核心目标 / Goal**：部署 **[合成供应商 (Crafting Supplier)](自动合成#合成供应商crafting-supplier)**。
*   **终极形态 / Ultimate State**：实现“按需合成”——当网络缺少某个组件时，系统会自动消耗原材料现场合成。
*   **提示 / Tip**：合成供应商支持递归调用，可以处理复杂的嵌套配方。

---

# 4. Logistica 模组攻略 / Guide

## 4.1. 游戏内指南 / In-Game Guidebook

游戏内指南可用，包含与本 wiki 大部分相同的信息。
An in-game guidebook is available that contains much of the same information as this wiki.

制作它需要 2 个「银沙」（或普通的「MCL」沙子）和 1 张「纸」，排列如下：
To craft it you need 2 `Silver Sand` (or regular `Sand` if playing MCL) and 1 `Paper` arranged like so:

![guidebook](images/guidebook.png){: width="30%" }

## 4.2. 阅读 Wiki / Reading the Wiki

要开始使用，请参阅侧边栏——第一步在[入门指南](入门-熔岩熔炉)页面。
To get started see the side bar - the first step are in the [Getting Started](https://github.com/ZenonSeth/logistica/wiki/Getting-Started:-The-Lava-Furnace) page.

### 如果使用 Mineclone2/Mineclonia / Note if using Mineclone2/Mineclonia
本指南以 `minetest_game` 为蓝本编写，但 Logistica 也支持 `Mineclone2` 和 `Mineclonia`（在本指南中统称为 MCL）。
This guide was written with `minetest_game` in mind, but Logistica also supports `Mineclone2` and `Mineclonia` (referred to collectively as MCL in this guide).

指南中显示的某些配方在玩 MCL 时可能有所不同。一般来说替代品尽可能接近——例如用「沙子」代替「银沙」，用「红石」代替「Mese」。有关确切信息，请参阅游戏内置的合成指南，或「熔岩熔炉」的合成指南了解熔岩炉特有的配方。
Some recipes shown in the guide may differ when playing MCL. Generally the substitutes are the closest possible equivalent - e.g. `Sand` instead of `Silver sand` and `Redstone` instead of `Mese`. For exact information refer to your game's built-in crafting guide, or the crafting guide of the `Lava Furnace` for lava furnace specific recipes.

![summary](images/summary.png)
