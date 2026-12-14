# Workbench guide · 工作台使用指南

## Open an artwork · 打开作品

After the artwork is ready, ask your coding agent to open it in the Code2Image Master workbench. Open the local URL it returns in your browser. To try the workbench from a terminal, follow the Showcase example.  
作品完成后，请 coding agent 用 Code2Image Master 工作台打开它，再在浏览器中访问返回的本地链接。想从终端体验工作台，可以按示例操作。[Open a Showcase example · 在工作台打开示例](execution-examples.md#how-much-evidence-fits--多少证据才够)

## Edit layers and parameters · 编辑图层和参数

1. Open **Layers** and select an editable text layer to change its wording, font, size or color. To add a text layer, open **Notes**, choose **Text**, then click the canvas. For a separate image layer, the Layers panel shows the position and size controls enabled for that layer.  
   打开**图层**，选中可编辑的文字图层，即可修改文字内容、字体、字号或颜色。要新增文字图层，打开**批注**，选择**文字**工具，再点击画布。独立图像图层会在图层面板显示该层开放的位置和尺寸选项。
2. Open **Parameters** to adjust the drawing settings available for this artwork. Text and layer edits show up on the canvas as you make them. When you finish editing, click **Update** to apply any pending parameters and save a rendered version.  
   打开**参数**，调整这幅作品开放的绘图设置。文字和图层的改动会即时显示在画布上。编辑完毕后点击**更新**，应用待生效的参数并保存一个成图版本。

The original artwork sits on a locked base layer. To revise shapes, composition or text baked into that base, mark the area and ask your agent to revise the source.  
原作位于锁定的底图图层。要修改底图中的造型、构图或已绘入图像的文字，可以框出位置，请 agent 从源码修改。

## Leave feedback for your agent · 给 Agent 留批注

1. In **Notes**, choose **Point** and click a spot, or choose **Region** and drag a rectangle. Describe what should change, then click **Save note**. Each saved note keeps a snapshot of the view it refers to.  
   在**批注**面板中，选择**点批注**点击一个位置，或选择**框批注**拖出矩形。写下修改意见后点击**保存批注**。每条已保存的批注都会保留当时的画面快照。
2. Open **Notes**, click **Copy handoff**, and paste the copied message into your agent conversation. After the agent revises the artwork, return to the workbench to check the result.  
   打开**批注**，点击**复制交接说明**，将复制的内容发回 agent 对话。Agent 完成修改后，可以回到工作台查看结果。

## Compare and export · 比较与导出

Once two rendered versions are available, open **Compare** and choose the baseline and comparison versions to view them side by side.  
有两个成图版本后，打开**对比**，选择基准版本和对照版本，即可并排查看。

Click **Export** to download the latest completed version as a PNG or source ZIP. If edits are pending, the dialog lets you update and export in one step or download the last completed version. The source ZIP includes the rendered image, the saved edits and rerun instructions.  
点击**导出**，将最新完成的版本下载为 PNG 或源码 ZIP。如果还有待更新的改动，可以更新并导出，也可以下载上次完成的版本。源码 ZIP 包含成图、已保存的改动和复跑说明。

## Reopen or stop the workbench · 重新打开或关闭工作台

If the browser loses its connection, reopen the workbench from the link returned by your agent. For a terminal session, run `workbench open` again to get the current URL, or `workbench stop` to shut down the local server. Saved feedback and versions stay in the artwork directory.  
如果浏览器断开连接，请通过 agent 返回的链接重新打开工作台。从终端启动时，可再次运行 `workbench open` 获取当前链接，或运行 `workbench stop` 停止本地服务。已保存的批注和版本会保留在作品目录中。[Terminal walkthrough · 终端操作示例](execution-examples.md#how-much-evidence-fits--多少证据才够)
