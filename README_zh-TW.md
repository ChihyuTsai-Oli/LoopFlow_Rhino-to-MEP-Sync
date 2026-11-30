[English Version](./README.md)

An open-source workflow automation tool developed by **蔡智聿 (Chihyu Tsai)**. [https://intro.chihyu-tsai.com](https://intro.chihyu-tsai.com)

---

# LoopFlow｜Rhino to MEP Sync

Rhino 發布建築殼 IFC 給 Revit 與 Archicad；BIM 端把幾何 IFC 送回 Rhino，當 Worksession 外參。**設計判斷只在 Rhino。** 交換只使用 IFC。BIM 端沒有 LoopFlow 外掛。

Rhino 端裝一份 `.yak`。

## 主要功能

- **樓層登記** — 手動建立各層水平封閉曲線，登記名稱與 FL 結構面高程
- **建築殼發布** — 依高程框把選取圖層寫成一份 IFC（長度單位公分）
- **高度校正** — BIM 裡的高度跟著 FL；`RMInbound` 把回來的幾何扣回 Rhino 模型 Z（不是停在建築標高數字上）
- **管線／牆外參** — BIM 匯出的 IFC 建成網面（不鎖定），手動另存後掛進工作檔對照
- **開案摘要** — 看設定資料夾與上次成功寫出的時間

沒有相機、燈光、即時連線。不要把外參幾何拿去出圖或當 Tag 來源。

完整說明見 [使用說明](./docs/README.md)。

## 快速開始

### 安裝

1. 開啟 Rhino 8 或 Rhino 9，命令列執行 `PackageManager`
2. 搜尋畫面名 **`loopflow Rhino to MEP Sync`** 並安裝
3. 或從 [Releases](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-MEP-Sync/releases) 下載 `loopflow-rhino-to-mep-sync-1.1.3-rh8_0-win.yak`，在 Package Manager 選擇從檔案安裝
4. **完全關掉 Rhino 再開**
5. 使用工具列 **LoopFlow R2M**。懸停名稱是 **R2M Open**、**R2M Storey**、**R2M Models**、**R2M Inbound**。若沒出現：**Tools → Options → Plug-ins**，勾選 **LoopFlow R2M**。仍沒有就打一次 `RMOpen`

指令名：`RMOpen`、`RMStorey`、`RMModels`、`RMInbound`。開始前先把 `.3dm` 存檔（Inbound 可用空白新檔）。`.3dm` 所在資料夾就是作業資料夾；設定與 IFC 在同層 `_LoopFlow_Config/loopflow_R2M/`。

## 基本工作流程

同一資料夾的整棟與單層共用一份 `config.json`。要對單層做 Inbound，請先對單層跑過 `RMModels`，校正值才會是單層的。

1. 畫各樓層高程框，跑 `RMStorey`。
2. 跑 `RMModels`，寫出 `models/R2M.ifc`。上一份會留成 `R2M_YYMMDD_HHMMSS.ifc`。整棟與單層要長期並存時，再把留下的時戳檔改成自己的名字。
3. Archicad：**檔案 → 開啟**該 IFC 當新檔。Revit：**連結 IFC**，再自建同高 Level 並開 Floor Plan。
4. 畫 3D 幾何（測試可用牆），內建匯出 **IFC4**，只出選取物件，座標不要另做偏移。
5. Rhino 空白檔跑 `RMInbound`（選工作檔 `config.json`），手動另存，再掛進工作檔的 Worksession。回來的高度會對上 Rhino 模型。

逐步見 [使用說明總覽](./docs/USER_GUIDE_zh-TW.md) 與 [指令逐項說明](./docs/COMMANDS_zh-TW.md)。

## 系統需求

- **Rhino 8 與 Rhino 9**（Windows）。兩邊裝同一份套件。
- **Archicad** 或 **Revit**（必須是 3D BIM）

交換只使用 **IFC**。Archicad：檔案 → 開啟當新檔（不要 Merge）。Revit：連結 IFC，再依框線高程自建 Level 並開 Floor Plan。

畫面為英文；本說明為正體中文。

## 支援與回報

- [Discussions](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-MEP-Sync/discussions)：提問與分享使用經驗
- [Issues](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-MEP-Sync/issues)：回報錯誤或提出建議
- [Changelog](./CHANGELOG.md)：查看已發布版本內容

LoopFlow 是由建築及室內設計師從實際工作中發展的單人專案。程式開發與文件整理使用 AI 協助；工作流程需求、設計決策與實務驗證仍以作者本人的專業經驗為基礎。

維護與回覆速度會依工作狀況調整。

## 相關專案

- [LoopFlow｜Half-automatic 2D/3D Sync](https://github.com/ChihyuTsai-Oli/LoopFlow/blob/main/README_zh-TW.md)
- [LoopFlow｜Rhino to Blender Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Blender-Sync/blob/main/README_zh-TW.md)
- [LoopFlow｜Rhino to Octane Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Octane-Sync/blob/main/README_zh-TW.md)
- [LoopFlow｜R2X Toolbar](https://github.com/ChihyuTsai-Oli/LoopFlow_R2X/blob/main/README_zh-TW.md)

## 授權與致謝

MIT。見 [LICENSE](./LICENSE)。圖示出處見 [CREDITS](./CREDITS.md)。
