[English Version](./README.md)

An open-source workflow automation tool developed by **蔡智聿 (Chihyu Tsai)**. [https://intro.chihyu-tsai.com](https://intro.chihyu-tsai.com)

---

# LoopFlow｜Rhino to MEP Sync

Rhino 發布建築殼 IFC 給 Revit 與 Archicad；BIM 端把幾何 IFC 送回 Rhino，當 Worksession 外參。**設計判斷只在 Rhino。** 交換只使用 IFC。BIM 端沒有 LoopFlow 外掛。

Rhino 端裝一份 `.yak`。

設計理念與應用情境：[ATLAS 介紹](https://chihyu-tsai.com/loopflow/r2m/)。

## 主要功能

- **樓層登記** — 手動建立各層水平封閉曲線，登記名稱與 FL 結構面高程
- **建築殼發布** — 依高程框把選取圖層寫成一份 IFC（長度單位公分）
- **高度校正** — 將 BIM 回傳的幾何對齊 Rhino 模型高度
- **管線／牆外參** — 將 BIM 幾何帶回 Rhino，作為對圖用的 Worksession 外參
- **開案摘要** — 看設定資料夾與上次成功寫出的時間

沒有相機、燈光、即時連線。不要把外參幾何拿去出圖或當 Tag 來源。

完整說明見 [使用說明](./docs/README.md)。

## 快速開始

在 Rhino 8／9 的 `PackageManager` 安裝 **loopflow Rhino to MEP Sync**，重新開啟 Rhino。使用 **LoopFlow R2M** 工具列；BIM 端使用 Archicad 或 Revit 內建的 IFC 功能。

[使用說明總覽](./docs/USER_GUIDE_zh-TW.md) · [指令說明](./docs/COMMANDS_zh-TW.md)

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

- [LoopFlow｜Semi-automated Design](https://github.com/ChihyuTsai-Oli/LoopFlow/blob/main/README_zh-TW.md)
- [LoopFlow｜Rhino to Blender Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Blender-Sync/blob/main/README_zh-TW.md)
- [LoopFlow｜Rhino to Octane Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Octane-Sync/blob/main/README_zh-TW.md)
- [LoopFlow｜R2X Toolbar](https://github.com/ChihyuTsai-Oli/LoopFlow_R2X/blob/main/README_zh-TW.md)

## 授權與致謝

MIT。見 [LICENSE](./LICENSE)。圖示出處見 [CREDITS](./CREDITS.md)。
