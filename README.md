🇰🇷 Korea IPTV 自动同步订阅

基于 GitHub Actions + GitHub Pages 的韩国 IPTV M3U 自动同步项目。

自动获取 daguanjian/tv-m3u8 项目中的韩国频道列表，并生成可供 IPTV 播放器使用的网络订阅地址。

✨ 项目功能
🔄 每 24 小时自动同步一次上游 M3U 文件
📡 自动获取最新韩国 IPTV 播放列表
📁 自动生成标准 .m3u 文件
🚀 使用 GitHub Pages 发布订阅地址
⚡ 支持 GitHub Actions 手动更新
💰 无需购买服务器，使用 GitHub 免费服务即可部署
📺 M3U 订阅地址

将下面的地址复制到 IPTV 播放器中：

text
https://raw.githubusercontent.com/johogil/my-ttvv/main/korea.m3u8
https://raw.githubusercontent.com/johogil/my-ttvv/main/korea2.m3u8

🌐 在线订阅主页
text
https://github.com/johogil/my-ttvv

⚙️ 自动更新机制

项目通过 GitHub Actions 定时执行同步任务。

项目	配置
同步频率	每 24 小时
执行时间	UTC 00:00
韩国时间	每天上午 09:00
数据来源	GitHub Raw
输出格式	M3U
发布方式	GitHub Pages

当上游文件发生变化时，自动更新仓库中的 korea.m3u。

🔧 手动更新

如果需要立即更新：

打开 GitHub 仓库。
进入 Actions。
选择 Auto Update Korea M3U。
点击 Run workflow。
等待任务执行完成。

看到绿色勾号代表任务成功。

🚀 部署方法
1. 创建 GitHub 仓库

创建一个名为 my-iptv 的公开仓库。

2. 上传项目文件

将本项目中的文件上传至仓库，并保持目录结构不变。

3. 开启 GitHub Actions

进入仓库的 Actions 页面，允许工作流运行。

4. 开启 GitHub Pages

进入：

Settings → Pages

设置：

Source：Deploy from a branch
Branch：main
Folder：/ (root)

保存即可。

5. 首次同步

进入 Actions，手动执行一次 Auto Update Korea M3U。

等待同步成功后，即可使用自己的 M3U 订阅地址。

⚠️ 注意事项
本项目只负责同步和发布 M3U 播放列表，不提供电视直播信号。
频道能否播放取决于上游提供的播放源是否有效。
GitHub Actions 的定时任务可能存在执行延迟。
GitHub Pages 发布和缓存刷新可能需要一定时间。
请遵守当地法律法规以及上游资源的使用条款。
本项目不保证所有频道长期可用。
📜 免责声明

本项目仅用于个人 IPTV 播放列表同步、管理和技术学习。

上游数据及播放地址的版权、合法性和可用性由相应资源提供方负责。使用者应自行确认资源的授权情况，并遵守适用法律法规。

Powered by GitHub Actions & GitHub Pages
