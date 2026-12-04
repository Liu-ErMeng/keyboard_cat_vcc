# 🐋 DeepSeek 鲨鱼娘 VCC · 键盘伙伴

**你敲一个键，她就伸手按下对应键帽。尾巴也会随操作轻摆。**

桌面角色换成了跪坐姿的 DeepSeek 鲨鱼娘 Q 版立绘。立绘已拆成身体、双手和尾巴三个图层：她静止时双手搭在腿上，按键时对应的手伸出去按键帽，回来时手放回原位；尾巴随操作轻摆。她还会随鼠标轻微移动。键盘、鼠标、浮字和窗口设置仍可使用；玩具菜单不会改变立绘姿势。

[🪟 Windows 下载](https://github.com/CaiXinlin0123/keyboard_cat_vcc/releases/latest) · [🍎 macOS 试用版](https://github.com/CaiXinlin0123/keyboard_cat_vcc/releases/tag/v1.0.0-macos-beta.1) · [💌 留言](https://github.com/CaiXinlin0123/keyboard_cat_vcc/issues)

## 🧺 第一次启动

**🪟 Windows 64 位**　打开上面的 Windows 下载页，在 **Assets** 里点 `keyboard-cat-windows-x64.zip`。右键压缩包选 **全部解压**，再双击 **启动小猫.bat**。启动文件和旁边的 `runtime` 文件夹要放在一起。包里自带 Python，打开就能见到小猫。

🏠 **桌面快捷方式**　Windows 版第一次启动时会创建「DeepSeek 鲨鱼娘 VCC」快捷方式。请保留解压后的文件夹；如果挪了位置，从新位置双击一次 **启动小猫.bat**。

**🍎 macOS 试用版**　在 Mac 下载页的 **Assets** 里点 `keyboard-cat-macos.zip`。双击解压，把 **小猫 VCC.app** 拖进「应用程序」，再从那里打开。在「系统设置 → 隐私与安全性 → 输入监控」里打开小猫的开关，然后**完全退出小猫，再打开一次**，让它跟上你的键盘节奏。🐾

**📬 小猫来报信**　Windows v1.4.0 起，小猫会在启动后、以及连续运行期间每隔 24 小时，到 GitHub 看看有没有更新的 Windows 正式版。同一版只主动提醒一次。点「查看更新并下载」可以看版本说明、下载新包，也可以选「稍后」，随时右键小猫点「检查更新…」。升级时先退出旧小猫，再解压并启动新版。

## 🦈 和鲨鱼娘一起工作

按键时，她的手会伸出去按下对应键帽，松开后收回到腿上。尾巴会在操作时轻摆，闲置后停止。右键打开菜单，可以调节大小、透明度和明暗度，也可以固定或移动窗口。

键盘、鼠标和浮字可以继续自定义。玩具菜单仍在，但静态立绘不会做对应动作。

## 🙈 共享屏幕时的小提醒

程序只在本机读取按键状态，不保存或上传输入内容。开启按键浮字时，旁边的人和观看屏幕共享的人也能看到字母和数字。开会前可以在「浮字按键提示」里关掉「显示浮字」，或把样式换成不显示字符的彩色气泡。

## 🧶 想从源码运行？

在 Windows 上安装带 Tkinter 的 Python。请保留 assets 文件夹和 sprite_art.py，再在项目目录运行

```powershell
python -m pip install Pillow
python black_cat.py
```

## 💌 留言

欢迎反馈问题和建议。请说明系统版本、程序版本、操作和结果。 [去 Issues 留个爪印 →](https://github.com/CaiXinlin0123/keyboard_cat_vcc/issues)
