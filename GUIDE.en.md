# Roomii · Set up your TV box

[Back to the project](README.en.md) · [Read online](https://nii-ai-labs.com/en/roomii/guide/) · [简体中文](GUIDE.md)

Have your phone and delivery card ready. Choose how to connect the box, then how to open the workspace.

[Download the offline PDF](https://nii-ai-labs.com/en/roomii/guide/roomii.pdf) · Save it before joining the hotspot.

<a id="wifi"></a>

## 01 How will the box get online?

**Ethernet (recommended)** Connect the box to a LAN port on your router, then plug in the power. Join the router’s Wi-Fi on your phone.

**Wi-Fi** Plug in the box. Have your Wi-Fi password and six-digit management code ready.

<a id="network"></a>

## 02 How will you open the workspace?

On HarmonyOS, go to [setup with 卓易通](#harmony). For Android and iPhone, choose a method below.

### A · Ethernet

<details>
<summary>Android app</summary>

1. Join home Wi-Fi on your phone. [Install Roomii](https://nii-ai-labs.com/en/roomii/android/) (Android 10+) and open the app.
2. Tap 添加设备 → 查找局域网设备. Check the ID and tap 添加, then 打开工作台.
3. Can’t find it? Tap 扫码添加设备 and scan **设备码** on the box. If asked, tap 已联网，添加.

</details>

<details>
<summary>Browser (iPhone or Android)</summary>

1. On home Wi-Fi, scan **设备码** with your phone camera and open the link in a browser.
2. If the camera won’t open the link, visit [Roomii](https://nii-ai-labs.com/go/), tap 扫码添加设备 → 打开相机扫码 and scan the same code. Check the address and tap 保存并使用.

</details>

### B · Wi-Fi

<details>
<summary>Android app</summary>

1. [Install Roomii](https://nii-ai-labs.com/en/roomii/android/) (Android 10+). Tap 添加设备 → 扫码添加设备 and scan **设备码** on the bottom of the box.
2. Choose 设置家庭 Wi-Fi → 连接盒子热点. Allow the temporary hotspot connection.
3. Enter the **six-digit management code**. Tap 查看家庭 Wi-Fi, choose your network, enter its password and tap 连接家庭 Wi-Fi.
4. At 配网成功, switch back to home Wi-Fi. Tap 连接工作台, then 打开工作台 on your device card.

</details>

<details>
<summary>Browser (iPhone or Android)</summary>

1. Join **Personal-Agent** in your phone’s Wi-Fi settings. No password is needed. Stay connected if warned there’s no internet.
2. Tap **开始配网** on the Roomii welcome screen. If you see a network sign-in notification, tap it first. If the page fails to open, visit [https://192.168.4.1/](https://192.168.4.1/) in your browser or use your phone camera to scan **网页配网码** in the booklet.
3. Check the certificate fingerprint against your card or the value after `#cert=` in the device QR link. Stop if you can’t verify it. Enter the **six-digit management code** on the bottom label and tap 进入设置. Select home Wi-Fi, enter its password and tap 连接并保存.
4. Once you see 配网成功, switch back to home Wi-Fi, return to the page and tap 打开工作台. If the window closed, scan the **device QR code** on the bottom label with your camera.

</details>

<details>
<summary>Can’t open the workspace? Find its local address</summary>

Join Personal-Agent and scan 网页配网码. Verify the certificate fingerprint on your card before entering the management code. Copy the address under Ethernet (有线网络) or Wi-Fi. Switch back to home Wi-Fi and paste the address into your browser.

<p align="center"><a href="docs/guide/address.png"><img src="docs/guide/address.png" width="288" alt="Example address and QR code."></a></p>
</details>

<a id="harmony"></a>

### HarmonyOS · Connect with 卓易通

**Connect to the box’s hotspot for initial setup, even with Ethernet.** Scan the device code inside Roomii. Scanning it with WeChat or a browser may show a blank page or error `-105`.

1. While online, [download the Roomii APK](https://nii-ai-labs.com/en/roomii/android/). Use 卓易通 to install or update to 0.4.3 or later. In WeChat, tap ··· → Open in Browser first.
2. Open Roomii in 卓易通. Tap **添加设备 → 鸿蒙设备**.
3. In Control Center, press and hold WLAN and join **Personal-Agent**. Stay connected if warned about internet access. If a setup page opens, return to Roomii.
4. Tap **已连上热点，扫码继续**. Scan the device code on the bottom of the box, enter its **six-digit management code** and tap 下一步.
5. **Already online?** Roomii reads the address automatically. Tap 重新读取地址 if you just plugged in Ethernet. **Not online yet?** Tap 设置家庭 Wi-Fi, select your home network, enter its password and tap 连接家庭 Wi-Fi.
6. Switch the phone back to home Wi-Fi. If Roomii found the address, tap **已切回，连接工作台**. If two addresses appear, choose the one on your phone’s network. After a new Wi-Fi setup, tap **连接工作台**.
7. In 我的设备, tap 打开工作台. Continue to step 03. Use the same device card next time.

<details>
<summary>Find the scan button</summary>

<p align="center"><a href="docs/guide/harmony.png"><img src="docs/guide/harmony.png" width="288" alt="After joining the hotspot, return to Roomii and tap the orange scan button."></a></p>
</details>

<a id="unlock"></a>

## 03 Unlock the workspace

At 打开工作台, enter your **device access code** (usually `12345` on a new box) and tap 解锁.

Change the default in More → Settings → Device. The six-digit management code is only for network setup.

<a id="model"></a>

## 04 Choose a service and say hello

Go to 更多 → 设置 → 模型服务. New factory builds include all five CLIs. Other boxes may need extra components.

<details open>
<summary>DeepSeek API</summary>

Create a key in the [DeepSeek console](https://platform.deepseek.com/api_keys). Tap 去设置, paste it and tap 验证并获取模型 to verify and save.

</details>

<a id="cli-workbuddy"></a>

<details>
<summary>WorkBuddy</summary>

Tap 登录 WorkBuddy and sign in with your Tencent account. On a phone, follow the link and return.

</details>

<a id="cli-doubao"></a>

<details>
<summary>Doubao</summary>

Doubao on RK3528 uses an experimental third-party ARM64 port. If you trust that component, tap 登录豆包 on a computer. Scan the code with the Doubao app and confirm. First startup can take a few minutes.

</details>

<a id="cli-codex"></a>

<details>
<summary>Codex</summary>

Tap 去登录. Use the device code and your ChatGPT account on the linked page, then return.

</details>

<a id="cli-claude"></a>

<details>
<summary>Claude Code</summary>

Open Claude Code, enter an Anthropic API key and choose a model after verification.

</details>

<a id="cli-antigravity"></a>

<details>
<summary>Antigravity</summary>

Use an eligible Google account on the authorization page. Paste the code back into Roomii and submit.

</details>

<details>
<summary>Custom API</summary>

Enter the OpenAI-compatible base URL and key. Tap 获取模型 or enter a model ID, then tap 保存.

</details>

> Your first service activates automatically. Send “Hello” in Assistant (助理). **Once you get a reply, you’re ready to use Roomii at home.**

<a id="internet"></a>

## 05 Use Roomii away from home (optional)

Keep your box powered on and online. Enable remote access at home, then follow the steps for your phone. For chat only, skip to [messaging channels](#channels).

<a id="remote"></a>

### Enable remote access

1. In the workspace, go to 更多 → 设置 → 设备. Change the default access code and remember the new one.
2. Under 远程访问, tap [cpolar 官网](https://www.cpolar.com/) to register and verify your identity. Return and tap [验证页面获取 Token](https://dashboard.cpolar.com/auth). Sign in and copy your token.
3. Paste the token in the workspace, check 使用 NII 固定入口 and tap 开启远程访问.

When NII 固定入口 appears, continue below. This link stays the same when the temporary cpolar address changes.

<details>
<summary>Where is the permanent link?</summary>

<p align="center"><a href="docs/guide/remote.png"><img src="docs/guide/remote.png" width="288" alt="The permanent NII link appears above the temporary cpolar address. Example only."></a></p>
</details>

<a id="install"></a>
<a id="android"></a>

### Android and HarmonyOS · Use the same device card

1. Use your existing card. New to Roomii? [Install the APK](https://nii-ai-labs.com/en/roomii/android/). On Android, find or scan the box under 添加设备. On HarmonyOS, use [卓易通](#harmony).
2. On home Wi-Fi, open and unlock the workspace in the app. **Roomii saves the permanent link automatically.**
3. In 我的设备, tap 管理 and check that 远程备用入口 shows 已保存. Away from home, tap 打开工作台 on the same card.

For manual IP entries, add the box by discovery or device code instead. To restore a removed link, open the local workspace in the app and tap 设置 → 远程访问 → 在 App 中保存远程备用入口.

<a id="iphone"></a>

### iPhone · Add to Home Screen (PWA)

1. Under [remote access](#remote), tap **复制固定入口**. Open the full link in Safari, including everything after `#`.
2. Tap Share → Add to Home Screen. Leave Open as Web App on if shown, then tap Add.
3. Open Roomii from the Home Screen. If asked, paste the same full link and tap 保存并使用. Unlock with your **device access code**.

<a id="channels"></a>
<a id="wechat"></a>

### Chat through a messaging channel

Use WeChat, Feishu or DingTalk for reminders and results. No app installation or public link is needed.

**For WeChat**, open the workspace on a computer so you can scan the code with your phone.

1. Open Channels → Connect a channel → WeChat (频道管理 → 连接频道 → 微信).
2. Scan with your own WeChat account, confirm your identity and tap 保存连接设置 to save.
3. Once you see 监听中, send your assistant a private message in WeChat.

Each box connects to one channel. Assistant replies in the workspace also appear in that private chat.

<a id="help"></a>

## Troubleshooting

**Setup page won’t open?** Stay on the hotspot and open `https://192.168.4.1/`. If the certificate fingerprint doesn’t match the card, stop before entering any credentials.

**Can’t join home Wi-Fi?** Check your password. Rescan or enter the network name manually. Try compatibility mode (兼容模式) if available.

**Lost the workspace address?** Rejoin the hotspot, copy the Wi-Fi address from the setup page, then switch back to home Wi-Fi.

**Only three model fields?** On older versions, enter the base URL, model ID and key and tap 保存并测试模型. For account sign-in, the box needs the WorkBuddy or Doubao component.

**Can’t connect from outside?** Check that the box is online. If you have your NII link but no saved card, tap 添加设备 → 输入连接地址 on Android and paste the full link, including everything after `#`. On iPhone, open it in Safari.

**Scan failed on HarmonyOS?** Stay on the hotspot and allow camera and local network access in 卓易通. Under [鸿蒙设备](#harmony), tap 无法扫码？粘贴设备码链接 to paste the full device link with its certificate fingerprint.

**Can’t find Add to Home Screen?** In Safari’s Share menu, scroll to Edit Actions. [Apple instructions](https://support.apple.com/guide/iphone/iphea86e5236/ios)

**No reply in WeChat?** Try the workspace first, then check the channel shows 监听中.

---

Keep codes, keys and private links safe. Model providers receive relevant content and may charge for use. cpolar relays remote traffic. The permanent link registers the box’s public key and public URL with NII.

[Install it yourself](INSTALL.en.md) · [Report a problem](https://github.com/NII-AI-Labs/roomii/issues)
