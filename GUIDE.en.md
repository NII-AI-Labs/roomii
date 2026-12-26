# Roomii · Set up your TV box

[Back to the project](README.en.md) · [Read online](https://nii-ai-labs.com/en/roomii/guide/) · [简体中文](GUIDE.md)

Have your phone and delivery card ready. Choose how to connect the box, then how to open the workspace.

[Download the offline PDF](https://nii-ai-labs.com/en/roomii/guide/roomii.pdf) · Save it before joining the hotspot.

<a id="wifi"></a>

## 01 How will the box get online?

**Ethernet (recommended)** Put the box beside your router. Connect it to a LAN port with an Ethernet cable, then plug in the power. Join the same router’s Wi-Fi on your phone.

**Wi-Fi** If a cable would be awkward, power on the box. Find your home Wi-Fi password and the six-digit management code on your card.

<a id="network"></a>

## 02 How will you open the workspace?

Under your connection type, open just one option. Android phones can also use a browser.

### A · Ethernet

<details>
<summary>Android app</summary>

1. Join home Wi-Fi on your phone. [Install Roomii](https://nii-ai-labs.com/en/roomii/android/) (Android 10+) and open the app.
2. Select the nearby box, check its ID against your card and tap 连接.
3. No box listed? Tap 扫码添加设备 and scan **设备码** on the card. Choose 已联网，连接 if asked.

</details>

<details>
<summary>Browser (iPhone or Android)</summary>

1. On home Wi-Fi, scan **设备码** with your phone camera and open the link in a browser.
2. If the camera won’t open the link, visit [Roomii](https://nii-ai-labs.com/go/), tap 扫码添加设备 → 打开相机扫码 and scan the same code. Check the address and tap 保存并使用.

</details>

### B · Wi-Fi

<details>
<summary>Android app</summary>

1. [Install Roomii](https://nii-ai-labs.com/en/roomii/android/) (Android 10+). Tap 扫码添加设备 and scan **设备码** on the card.
2. Choose 设置家庭 Wi-Fi → 连接盒子热点. Allow the temporary hotspot connection.
3. Enter the **six-digit management code**. Tap 查看家庭 Wi-Fi, choose your network, enter its password and tap 连接家庭 Wi-Fi.
4. When you see 配网成功, check your phone is back on home Wi-Fi and tap 打开工作台.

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

<p align="center"><a href="docs/guide/address.png"><img src="docs/guide/address.png" width="288" alt="Copy your own workspace address. The address and QR code shown here are examples."></a></p>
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

Keep your box powered on and online. For full access away from home, get your permanent link, then follow the instructions for your phone. For chat only, skip to [messaging channels](#channels).

<a id="remote"></a>

### Copy your permanent NII link

1. On home Wi-Fi, make sure you’ve changed the default device access code. Sign in to [cpolar](https://www.cpolar.com/), verify your identity and copy the [dashboard token](https://dashboard.cpolar.com/auth).
2. Under More → Settings → Remote access (更多 → 设置 → 远程访问), paste the token. Check 使用 NII 固定入口 and tap 开启远程访问.
3. Under NII 固定入口, tap **Copy permanent link** (复制固定入口). Keep the full link, including everything after `#`.

Use your own NII link. The temporary cpolar address below it may change.

<details>
<summary>Where is the permanent link?</summary>

<p align="center"><a href="docs/guide/remote.png"><img src="docs/guide/remote.png" width="288" alt="Tap 复制固定入口 under the first address in your own workspace."></a></p>
</details>

<a id="install"></a>
<a id="android"></a>

### Android · Install the APK

1. [Download Roomii for Android](https://nii-ai-labs.com/en/roomii/android/) in a browser and install it (Android 10+). In WeChat, tap ··· → Open in Browser.
2. Tap 粘贴固定入口或输入 IP 地址, paste the full link and tap 连接工作台. On another screen, you can display your NII code and scan it with 扫码添加设备 in the app.
3. Unlock with your **device access code**. The app remembers the last box you used.

At home, select a nearby device without opening a tunnel. To use the permanent link when away, select your local device by name and choose 在 App 中保存远程备用入口 in the workspace remote access settings.

<a id="iphone"></a>

### iPhone · Add to Home Screen (PWA)

1. Open [your permanent NII link](#remote) in Safari.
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

**Can’t connect from outside?** Check the box is online. After a link reset, copy the new link to your phone.

**Which code?** In the app, scan 设备码 at home or the NII code for remote access. Use your phone camera for 网页配网码.

**Can’t find Add to Home Screen?** In Safari’s Share menu, scroll to Edit Actions. [Apple instructions](https://support.apple.com/guide/iphone/iphea86e5236/ios)

**No reply in WeChat?** Try the workspace first, then check the channel shows 监听中.

---

Keep codes, keys and private links safe. Model providers receive relevant content and may charge for use. cpolar relays remote traffic. The permanent link registers the box’s public key and public URL with NII.

[Install it yourself](INSTALL.en.md) · [Report a problem](https://github.com/NII-AI-Labs/roomii/issues)
