# LoopFlow R2M 指令說明

[使用說明總覽](./USER_GUIDE_zh-TW.md) · [安裝](../README_zh-TW.md)

Rhino 指令可從命令列或 LoopFlow R2M 工具列執行。BIM 端使用軟體內建 IFC 功能，不需安裝 LoopFlow。

| 指令 | 用途與必要操作 |
|---|---|
| `RMOpen` | 開啟專案設定、IFC 資料夾與使用說明。 |
| `RMStorey` | 選取每層的水平封閉高程框，登記樓層名稱及 **FL 結構面高程**。框請畫得比外牆大；整棟選 WholeBuilding，只做部分樓層選 PartialStoreys。跨層物件涉及的樓層也要有框。 |
| `RMModels` | 儲存 .3dm 後，選圖層與 IFC 類型，發布建築殼 `R2M.ifc`。天花選 `IfcCovering`；未改類型時預設 `IfcPlate`。 |
| `RMInbound` | 在 Rhino 空白檔讀入 BIM 匯出的 IFC4，依原專案設定校正高度。完成後自行儲存 .3dm，並掛到工作檔的 Worksession。 |

**FL** 是結構面高程，與完成面 **FFL** 不同。高程框畫在 Rhino 模型對應的高度；登記 FL 時填建築標高。

## BIM 收檔與回傳

| 軟體 | 收建築殼 | 回傳幾何 |
|---|---|---|
| Archicad | 將 `R2M.ifc` 開啟為新檔。 | 選取需要的 3D 物件，匯出 IFC4。 |
| Revit | 連結 `R2M.ifc`，建立對應 Level 與 Floor Plan。 | 選取需要的 3D 物件，匯出 IFC4。 |

回傳時不要另做座標偏移。外參只供對圖與抓點，不作出圖或 Tag 來源。若要匯入部分樓層的幾何，先對該部分樓層執行 `RMModels`，再執行 `RMInbound`。

---

[LoopFlow R2M 導覽](./README.md) · [使用說明總覽](./USER_GUIDE_zh-TW.md) · 指令說明
