# LoopFlow R2M 使用說明總覽

R2M 讓 Rhino 把建築殼交給 Archicad 或 Revit，再把 BIM 幾何帶回 Rhino 當 Worksession 外參。設計修改仍在 Rhino 完成。安裝見 [專案主頁](../README_zh-TW.md)，操作見 [指令說明](./COMMANDS_zh-TW.md)。

1. 在 Rhino 畫各樓層的水平封閉高程框，以 `RMStorey` 登記樓層名稱與 **FL 結構面高程**。
2. 儲存 .3dm，以 `RMModels` 選圖層發布建築殼 IFC。
3. BIM 端接收 IFC：Archicad **開啟為新檔**；Revit **連結 IFC**，並建立對應的 Level 與 Floor Plan。
4. 在 BIM 建立需要參照的 3D 幾何，選取後匯出 **IFC4**，不另做座標偏移。
5. 在 Rhino 空白檔執行 `RMInbound`，選 BIM IFC 及原專案設定。自行儲存為 .3dm，再掛到工作檔的 Worksession。

外參供對圖與抓點；不要用作出圖或 Tag 來源。若同一專案同時做整棟與單層，匯入單層 IFC 前，先對單層執行 `RMModels`，讓高度校正與該層一致。

---

[LoopFlow R2M 導覽](./README.md) · 使用說明總覽 · [指令說明](./COMMANDS_zh-TW.md)
