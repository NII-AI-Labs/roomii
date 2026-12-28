# Roomii · 开箱使用手册

[返回项目](README.md) · [在线阅读](https://nii-ai-labs.com/roomii/guide/) · [English](GUIDE.en.md)

准备好手机和交付卡。只需选择一种联网方式和一种打开方式。

[下载离线 PDF](https://nii-ai-labs.com/roomii/guide/roomii.pdf) · 连盒子热点前可以先保存。

<a id="wifi"></a>

## 01 盒子怎么联网？

**网线连接（推荐）**　用网线连接盒子和路由器的 LAN 口，再接通电源。手机连同一路由器的 Wi-Fi。

**Wi-Fi 连接**　不方便拉网线时，给盒子接通电源，准备好家庭 Wi-Fi 密码和交付卡上的 6 位设备管理码。

<a id="network"></a>

## 02 用什么打开工作台？

鸿蒙手机请直接看[鸿蒙 · 卓易通](#harmony)。安卓和 iPhone 按联网方式选择下面的一栏。

### A · 网线连接

<details>
<summary>安卓 App</summary>

1. 手机连家庭 Wi-Fi，[下载安装 Roomii](https://nii-ai-labs.com/roomii/android/)（安卓 10 及以上），打开 App。
2. 点「添加设备 → 查找局域网设备」，核对编号后点「添加 → 打开工作台」。
3. 没找到？选「扫码添加设备」扫盒底**设备码**。若有提示，选「已联网，添加」。

</details>

<details>
<summary>网页（iPhone、安卓均可）</summary>

1. 手机连家庭 Wi-Fi，用系统相机扫交付卡上的**设备码**，在浏览器打开工作台。
2. 相机无法打开？在 [Roomii 网页](https://nii-ai-labs.com/go/)点「扫码添加设备 → 打开相机扫码」，扫同一个码，核对地址后点「保存并使用」。

</details>

### B · Wi-Fi 连接

<details>
<summary>安卓 App</summary>

1. [下载安装 Roomii](https://nii-ai-labs.com/roomii/android/)（安卓 10 及以上）。点「添加设备 → 扫码添加设备」，扫盒底的**设备码**。
2. 选「设置家庭 Wi-Fi → 连接盒子热点」，按系统提示允许连接。
3. 输入 **6 位设备管理码**，点「查看家庭 Wi-Fi」。选家里的网络，输入 Wi-Fi 密码，点「连接家庭 Wi-Fi」。
4. 看到「配网成功」，手机切回家庭 Wi-Fi，点「连接工作台」。在「我的设备」点「打开工作台」。

</details>

<details>
<summary>网页（iPhone、安卓均可）</summary>

1. 手机打开 Wi-Fi 设置，连接盒子热点 **Personal-Agent**。无需密码，提示“无互联网”时选择保持连接。
2. 在弹出的 Roomii 页面点「**开始配网**」。若只看到「登录网络」通知，先点开。没弹出或打不开时，在手机浏览器打开 [https://192.168.4.1/](https://192.168.4.1/)，也可用手机相机扫手册上的**网页配网码**。
3. 核对配网页证书指纹（见交付卡或盒底设备码链接的 `#cert=` 后），无法确认时请停止。输入盒底 **6 位设备管理码**，点「进入设置」。选择家庭 Wi-Fi，输入密码，点「连接并保存」。
4. 看到「配网成功」后，手机切回家庭 Wi-Fi，再回到这个页面点「打开工作台」。若窗口已关闭，用手机相机扫盒底**设备码**。

</details>

<details>
<summary>打不开工作台？在配网页查看局域网地址</summary>

手机连盒子热点 Personal-Agent，扫「网页配网码」。核对交付卡上的证书指纹后，输入管理码。复制「有线网络」或「Wi-Fi」下的工作台地址，切回家庭 Wi-Fi 后在浏览器打开。

<p align="center"><a href="docs/guide/address.png"><img src="docs/guide/address.png" width="288" alt="地址和二维码仅作示例。"></a></p>
</details>

<a id="harmony"></a>

### 鸿蒙 · 用卓易通连接盒子

**即使插了网线，首次添加也要先连盒子热点。** 请在 Roomii 里扫盒底设备码。用微信或浏览器直接扫可能出现白屏或 `-105`。

1. 手机联网时[下载 Roomii APK](https://nii-ai-labs.com/roomii/android/)，用卓易通安装或更新到 0.4.3 及以上。微信内请点右上角「··· → 在浏览器打开」。
2. 在卓易通里打开 Roomii，点「**添加设备 → 鸿蒙设备**」。
3. 在手机控制中心长按 WLAN，连盒子热点 **Personal-Agent**。提示无法上网时，选「保持连接」。如果弹出配网页，直接回到 Roomii。
4. 点「**已连上热点，扫码继续**」，扫盒底设备码，输入盒底 **6 位设备管理码**，点「下一步」。
5. **盒子已联网**，App 会自动读取地址。刚插上网线可点「重新读取地址」。**还没联网**，点「设置家庭 Wi-Fi」，选家庭网络，输入密码，点「连接家庭 Wi-Fi」。
6. 手机切回家庭 Wi-Fi。已读到地址时，点「**已切回，连接工作台**」。如果列出两个地址，选与手机同一网络的地址。刚配好 Wi-Fi 时，点「**连接工作台**」。
7. 在「我的设备」点「打开工作台」，继续第 03 步。以后直接用这张设备卡片。

<details>
<summary>查看鸿蒙扫码按钮</summary>

<p align="center"><a href="docs/guide/harmony.png"><img src="docs/guide/harmony.png" width="288" alt="连上盒子热点后，回到 Roomii 点橙色扫码按钮。"></a></p>
</details>

<a id="unlock"></a>

## 03 解锁工作台

看到「打开工作台」和访问码输入框，就说明手机已经连上盒子。输入**设备访问码**，点「解锁」。初始码通常是 `12345`，改过就用新码。

第一次解锁后，到「更多 → 设置 → 设备」修改访问码。交付卡上的 6 位管理码只在配网时使用。

<a id="model"></a>

## 04 选一个模型服务，和助理打个招呼

在「更多 → 设置 → 模型服务」任选一种。看重响应速度，推荐 DeepSeek API。新版出厂盒子已装好五种 CLI。自装或旧版设备如缺少组件，请先补齐。

<details open>
<summary>DeepSeek API</summary>

在 [DeepSeek 开放平台](https://platform.deepseek.com/api_keys)创建 API Key。在「DeepSeek」点「去设置」，粘贴密钥，点「验证并获取模型」。验证成功后自动保存。

</details>

<a id="cli-workbuddy"></a>

<details>
<summary>WorkBuddy</summary>

点「登录 WorkBuddy」，用腾讯账号扫码授权。只有一部手机时，点「打开 WorkBuddy 授权页」，授权后返回工作台。

</details>

<a id="cli-doubao"></a>

<details>
<summary>豆包</summary>

RK3528 版使用第三方 ARM64 移植组件，目前为实验功能。确认信任该组件后，用电脑打开工作台，点「登录豆包」。用手机上的豆包 App 扫码确认。首次准备可能需要几分钟。

</details>

<a id="cli-codex"></a>

<details>
<summary>Codex</summary>

点「去登录」，复制设备码，打开授权页，用 ChatGPT 账号确认。返回工作台后选择模型。

</details>

<a id="cli-claude"></a>

<details>
<summary>Claude Code</summary>

在 Claude Code 卡片中填入 Anthropic API Key，验证后选择模型。

</details>

<a id="cli-antigravity"></a>

<details>
<summary>Antigravity</summary>

打开 Google 授权页，用有使用资格的账号登录。将授权码粘贴回工作台并提交。

</details>

<details>
<summary>自定义 API</summary>

填写兼容 OpenAI 的接口根地址和所需密钥。点「获取模型」选择模型，或手动填写模型 ID，再点「保存」。

</details>

> 首个配置好的服务会自动激活。打开「助理」，发一句“你好”。**收到回复，在家就能用了。**

<a id="internet"></a>

## 05 出门也想用 Roomii？（可选）

保持盒子通电、联网。在家开启远程访问，再按手机系统完成设置。只需收发消息？可跳到[频道连接](#channels)。

<a id="remote"></a>

### 开启远程访问

1. 在工作台「更多 → 设置 → 设备」修改默认访问码并记住新码。
2. 切到「远程访问」，点「[cpolar 官网](https://www.cpolar.com/)」注册并实名认证。返回后点「[验证页面获取 Token](https://dashboard.cpolar.com/auth)」，登录并复制 Token。
3. 回到工作台粘贴 Token，勾选「使用 NII 固定入口」，点「开启远程访问」。

看到「NII 固定入口」后，按下面的手机类型继续。即使 cpolar 临时地址变化，固定入口仍可用。

<details>
<summary>看图找固定入口</summary>

<p align="center"><a href="docs/guide/remote.png"><img src="docs/guide/remote.png" width="288" alt="上方是 NII 固定入口，下方是 cpolar 临时地址。图中仅为示例。"></a></p>
</details>

<a id="install"></a>
<a id="android"></a>

### 安卓和鸿蒙 · 用原来的设备卡片

1. 已添加盒子就用原卡片。首次[下载安装 Roomii](https://nii-ai-labs.com/roomii/android/) 后，安卓在「添加设备」中查找或扫码，鸿蒙按[卓易通步骤](#harmony)添加。
2. 连家庭 Wi-Fi，在 App 内打开并解锁工作台。**App 会自动保存固定入口**，无需粘贴链接。
3. 回到「我的设备」，点「管理」，确认「远程备用入口」显示「已保存」。出门后，在原卡片点「打开工作台」即可。

手填 IP 的设备请改用局域网查找或设备码添加。曾移除备用入口？在 App 内打开本地工作台，点「设置 → 远程访问 → 在 App 中保存远程备用入口」。

<a id="iphone"></a>

### iPhone · 添加到主屏幕（PWA）

1. 在[远程访问](#remote)点「**复制固定入口**」，用 Safari 打开完整链接，保留 `#` 后的内容。
2. 点「共享 → 添加到主屏幕」。如有「作为网页 App 打开」，保持开启，再点「添加」。
3. 从主屏幕打开 Roomii。若提示连接盒子，粘贴同一个完整入口，点「保存并使用」，再用**设备访问码**解锁。

<a id="channels"></a>
<a id="wechat"></a>

### 也可以通过频道联系助理

用微信、飞书或钉钉接收提醒和任务结果。无需安装 Roomii 或开启公网访问。

**以微信为例**，建议用电脑打开工作台，方便手机扫码。

1. 打开「频道管理 → 连接频道」，选择「微信」。
2. 用本人微信扫码，按提示确认身份，点「保存连接设置」。
3. 看到「监听中」后，给助理发条微信试试。

每台盒子只能连接一个频道。工作台里的助理回复也会同步到这条私聊。

<a id="help"></a>

## 常见问题

**打不开配网页？** 确认手机仍连着盒子热点，在浏览器打开 `https://192.168.4.1/`。遇到证书警告时，核对交付卡上的指纹。无法确认时不要输入密码。

**连不上家庭 Wi-Fi？** 检查密码。找不到网络时点「重新扫描」，也可以手动输入网络名称。连接失败时可试试「兼容模式」。

**工作台地址忘了？** 用安卓 App 重新查找，或扫「设备码」。没有设备码或路由器不支持设备名时，可连回盒子热点查看 IP。访客网络隔离和部分 VPN 会影响局域网访问。

**只有地址、模型名称和密钥三个输入框？** 旧版请按服务商说明填写，点「保存并测试模型」。如果提示 CLI 未安装，请补齐对应组件。

**在外面打不开工作台？** 检查盒子是否在线。若没有已保存的入口，但手边有自己的 NII 完整链接，安卓可点「添加设备 → 输入连接地址」，粘贴链接（含 `#` 后的内容）。iPhone 用 Safari 打开。

**鸿蒙找不到设备或扫码报错？** 回到[鸿蒙设备](#harmony)，确认手机仍连着盒子热点。允许卓易通访问相机和局域网。无法扫码时点「无法扫码？粘贴设备码链接」，输入含证书指纹的完整设备码链接。

**iPhone 找不到「添加到主屏幕」？** 在 Safari 点「共享」，滑到底部，在「编辑操作」里添加。[查看 Apple 说明](https://support.apple.com/zh-cn/guide/iphone/iphea86e5236/ios)

**微信没有回复？** 先看工作台里的助理能否回复，再检查频道是否显示「监听中」。

---

请妥善保管访问码、密钥和私人链接。模型服务会收到任务所需的内容，可能产生费用。开启公网访问后，流量由 cpolar 转发。启用固定入口会向 NII 登记设备公钥和公网地址。

[自行安装](INSTALL.md) · [反馈问题](https://github.com/NII-AI-Labs/roomii/issues)
