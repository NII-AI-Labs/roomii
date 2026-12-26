# Roomii · 开箱使用手册

[返回项目](README.md) · [在线阅读](https://nii-ai-labs.com/roomii/guide/) · [English](GUIDE.en.md)

准备好手机和交付卡。只需选择一种联网方式和一种打开方式。

[下载离线 PDF](https://nii-ai-labs.com/roomii/guide/roomii.pdf) · 连盒子热点前可以先保存。

<a id="wifi"></a>

## 01 盒子怎么联网？

**网线连接（推荐）**　把盒子放在路由器旁，用网线连接盒子和路由器的 LAN 口，再接通电源。手机连同一路由器的 Wi-Fi。

**Wi-Fi 连接**　不方便拉网线时，给盒子接通电源，准备好家庭 Wi-Fi 密码和交付卡上的 6 位设备管理码。

<a id="network"></a>

## 02 用什么打开工作台？

按上面选的联网方式，只展开一种操作方法。安卓手机也可以直接用网页。

### A · 网线连接

<details>
<summary>安卓 App</summary>

1. 手机连家庭 Wi-Fi，[下载安装 Roomii](https://nii-ai-labs.com/roomii/android/)（安卓 10 及以上），打开 App。
2. 在发现的设备中点选自己的盒子，核对交付卡上的编号，点「连接」。
3. 没找到？点「扫码添加设备」，扫交付卡上的**设备码**。若出现选择，点「已联网，连接」。

</details>

<details>
<summary>网页（iPhone、安卓均可）</summary>

1. 手机连家庭 Wi-Fi，用系统相机扫交付卡上的**设备码**，在浏览器打开工作台。
2. 相机无法打开？在 [Roomii 网页](https://nii-ai-labs.com/go/)点「扫码添加设备 → 打开相机扫码」，扫同一个码，核对地址后点「保存并使用」。

</details>

### B · Wi-Fi 连接

<details>
<summary>安卓 App</summary>

1. [下载安装 Roomii](https://nii-ai-labs.com/roomii/android/)（安卓 10 及以上）。打开 App，点「扫码添加设备」，扫交付卡上的**设备码**。
2. 选「设置家庭 Wi-Fi → 连接盒子热点」，按系统提示允许连接。
3. 输入 **6 位设备管理码**，点「查看家庭 Wi-Fi」。选家里的网络，输入 Wi-Fi 密码，点「连接家庭 Wi-Fi」。
4. 看到「配网成功」，确认手机已切回家庭 Wi-Fi，再点「打开工作台」。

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

<p align="center"><a href="docs/guide/address.png"><img src="docs/guide/address.png" width="288" alt="复制自己盒子的工作台地址。图中的地址和二维码仅作示例。"></a></p>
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

让家里的盒子保持通电、联网。想在外面打开完整工作台，先取得自己的固定入口，再按手机系统安装。只需收发消息？可跳到[频道连接](#channels)。

<a id="remote"></a>

### 先复制自己的 NII 固定入口

1. 在家里打开工作台，确认已修改初始设备访问码。登录 [cpolar](https://www.cpolar.com/)，完成实名认证，从[控制台](https://dashboard.cpolar.com/auth)复制 Token。
2. 在「更多 → 设置 → 远程访问」粘贴 Token，勾选「使用 NII 固定入口」，点「开启远程访问」。
3. 出现「NII 固定入口」后，点「**复制固定入口**」。保存完整链接，包括 `#` 后面的内容。

请用自己的 NII 固定入口连接盒子。下方的 cpolar 临时地址会变。

<details>
<summary>看图找固定入口</summary>

<p align="center"><a href="docs/guide/remote.png"><img src="docs/guide/remote.png" width="288" alt="在自己的工作台点上方的「复制固定入口」。图中地址仅作示例。"></a></p>
</details>

<a id="install"></a>
<a id="android"></a>

### 安卓手机 · 安装 APK

1. 用手机浏览器[下载 Roomii APK](https://nii-ai-labs.com/roomii/android/)（安卓 10 及以上）。微信内请点右上角「··· → 在浏览器打开」，再下载安装。
2. 打开 App，点「粘贴固定入口或输入 IP 地址」，粘贴完整链接，点「连接工作台」。如果用电脑显示固定入口，也可点「扫码添加设备」扫描该入口的二维码。
3. 输入**设备访问码**解锁。以后打开 App 会自动连接上次使用的盒子。

只在家用时可直接选择发现的设备，无需开启远程访问。通过设备编号连接后，如已开启 NII 固定入口，可在工作台「设置 → 远程访问」点「在 App 中保存远程备用入口」。下次启动优先连接本地，找不到时再走固定入口。

<a id="iphone"></a>

### iPhone · 添加到主屏幕（PWA）

1. 用 Safari 打开[自己盒子的 NII 固定入口](#remote)。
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

**在外面打不开工作台？** 检查盒子仍在线、固定入口已同步。重置过入口时，请重新复制完整链接并在手机上更新。

**安卓 App 扫哪个码？** 在 App 里配网或连接本地工作台都扫「设备码」，远程扫「NII 固定入口」码。「网页配网码」请用手机相机扫。

**iPhone 找不到「添加到主屏幕」？** 在 Safari 点「共享」，滑到底部，在「编辑操作」里添加。[查看 Apple 说明](https://support.apple.com/zh-cn/guide/iphone/iphea86e5236/ios)

**微信没有回复？** 先看工作台里的助理能否回复，再检查频道是否显示「监听中」。

---

请妥善保管访问码、密钥和私人链接。模型服务会收到任务所需的内容，可能产生费用。开启公网访问后，流量由 cpolar 转发。启用固定入口会向 NII 登记设备公钥和公网地址。

[自行安装](INSTALL.md) · [反馈问题](https://github.com/NII-AI-Labs/roomii/issues)
