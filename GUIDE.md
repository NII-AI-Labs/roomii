# Roomii · 开箱使用手册

[返回项目](README.md) · [在线阅读](https://nii-ai-labs.com/roomii/guide/) · [English](GUIDE.en.md)

给盒子通电，准备好手机、交付卡和家庭 Wi-Fi 密码。六位管理码见交付卡或盒底。

[下载离线 PDF](https://nii-ai-labs.com/roomii/guide/roomii.pdf) · 建议先保存，连上盒子热点后也能查看。

<a id="wifi"></a>

## 01 连接你的盒子

**已插网线**　手机连家庭 Wi-Fi，在安卓 App 点选盒子，或用相机、[Roomii 网页](https://nii-ai-labs.com/go/)扫「设备码」。直接到第 03 步。

**安卓配网**　在 App 扫「设备码」，选「设置家庭 Wi-Fi」，允许连接热点，输入管理码。

**网页配网**　连 **Personal-Agent**，无网络也保持连接。用手机相机扫「网页配网码」或[点此打开配网页](https://192.168.4.1/)，核对卡上证书指纹后输入管理码。

<a id="network"></a>

## 02 让盒子连上家里的 Wi-Fi

在「设置 Wi-Fi」选家庭网络，输入密码，点「连接并保存」。成功后保留本页。

<details>
<summary>如果浏览器打不开设备名，怎样用 IP 地址？</summary>

<p align="center"><a href="docs/guide/address.png"><img src="docs/guide/address.png" width="288" alt="请复制自己盒子上的 Wi-Fi 地址。图中地址和二维码仅作示例。"></a></p>
</details>

<a id="unlock"></a>

## 03 手机切回家庭 Wi-Fi，打开工作台

点「**打开工作台**」，用**设备访问码**解锁。初始码通常为 `12345`，请在「更多 → 设置 → 设备」修改。

<a id="model"></a>

## 04 选一个模型服务，和助理打个招呼

在「更多 → 设置 → 模型服务」任选一种。看重响应速度，推荐 DeepSeek API。已安装对应组件的盒子也可以用账号登录。

<details open>
<summary>DeepSeek API</summary>

在 [DeepSeek 开放平台](https://platform.deepseek.com/api_keys)创建 API Key。在「DeepSeek」点「去设置」，粘贴密钥，点「验证并获取模型」。验证成功后自动保存。

</details>

<details>
<summary>WorkBuddy</summary>

点「登录 WorkBuddy」，用腾讯账号扫码授权。只有一部手机时，点「打开 WorkBuddy 授权页」，授权后返回工作台。

</details>

<details>
<summary>豆包</summary>

用电脑打开工作台，点「登录豆包」。用手机上的豆包 App 扫码确认。首次准备可能需要几分钟。

</details>

<details>
<summary>自定义 API</summary>

填写兼容 OpenAI 的接口根地址和所需密钥。点「获取模型」选择模型，或手动填写模型 ID，再点「保存」。

</details>

> 首个配置好的服务会自动激活。打开「助理」，发一句“你好”。**收到回复，在家就能用了。**

<a id="internet"></a>

## 05 把 Roomii 装到手机上，出门也能用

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

**只有地址、模型名称和密钥三个输入框？** 旧版请按服务商说明填写，点「保存并测试模型」。如果 WorkBuddy 或豆包提示未安装，需要另装对应组件。

**在外面打不开工作台？** 检查盒子仍在线、固定入口已同步。重置过入口时，请重新复制完整链接并在手机上更新。

**安卓 App 扫哪个码？** 在家扫「设备码」，远程扫「NII 固定入口」码。「网页配网码」请用手机相机扫。

**iPhone 找不到「添加到主屏幕」？** 在 Safari 点「共享」，滑到底部，在「编辑操作」里添加。[查看 Apple 说明](https://support.apple.com/zh-cn/guide/iphone/iphea86e5236/ios)

**微信没有回复？** 先看工作台里的助理能否回复，再检查频道是否显示「监听中」。

---

请妥善保管访问码、密钥和私人链接。模型服务会收到任务所需的内容，可能产生费用。开启公网访问后，流量由 cpolar 转发。启用固定入口会向 NII 登记设备公钥和公网地址。

[自行安装](INSTALL.md) · [反馈问题](https://github.com/NII-AI-Labs/personal-agent-live-in-TV/issues)
