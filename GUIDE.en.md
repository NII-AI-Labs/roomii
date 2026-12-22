# Roomii · Set up your TV box

[Back to the project](README.en.md) · [Read online](https://nii-ai-labs.com/en/roomii/guide/) · [简体中文](GUIDE.md)

Plug in the box. Have your phone, delivery card and home Wi-Fi password ready. Find the six-digit management code on the card or box.

[Download the offline PDF](https://nii-ai-labs.com/en/roomii/guide/roomii.pdf) · Save it before switching to the box’s hotspot.

<a id="wifi"></a>

## 01 Connect to your box

**Ethernet** — On home Wi-Fi, pick the box in the app or scan 设备码 with your camera or [online](https://nii-ai-labs.com/go/). Go to step 03.

**Android** — Scan 设备码 in the app. Tap 设置家庭 Wi-Fi, allow the connection and enter the management code.

**Browser** — Join **Personal-Agent** and stay connected. Scan 网页配网码 or [open setup](https://192.168.4.1/). Check the certificate fingerprint on the card and enter the management code.

<a id="network"></a>

## 02 Connect the box to home Wi-Fi

In 设置 Wi-Fi, select home Wi-Fi, enter the password and tap 连接并保存. Keep the tab open.

<details>
<summary>Where do I copy the workspace address?</summary>

<p align="center"><a href="docs/guide/address.png"><img src="docs/guide/address.png" width="288" alt="Copy the Wi-Fi address shown on your own box. The address and QR code here are examples."></a></p>
</details>

<a id="unlock"></a>

## 03 Switch your phone back to home Wi-Fi

Tap 打开工作台. Unlock with the **access code** (usually `12345`). Change it in More → Settings → Device.

<a id="model"></a>

## 04 Choose a service and say hello

Choose one under More → Settings → Model services (更多 → 设置 → 模型服务). For speed, try DeepSeek API first. Account sign-in requires the corresponding component on the box.

<details open>
<summary>DeepSeek API</summary>

Create an API key in the [DeepSeek console](https://platform.deepseek.com/api_keys). Under DeepSeek, tap 去设置, paste the key and tap 验证并获取模型. The box saves the key after validation.

</details>

<details>
<summary>WorkBuddy</summary>

Tap 登录 WorkBuddy and use your Tencent account to authorize. On a single phone, open the authorization link and return after signing in.

</details>

<details>
<summary>Doubao</summary>

Tap 登录豆包 on a computer. Scan the code with the Doubao app and confirm. First startup can take a few minutes.

</details>

<details>
<summary>Custom API</summary>

Enter the OpenAI-compatible base URL and key if required. Tap 获取模型 to choose a model or enter its ID manually, then tap 保存.

</details>

> Your first service activates automatically. Send “Hello” in Assistant (助理). **Once you get a reply, you’re ready to use Roomii at home.**

<a id="internet"></a>

## 05 Set up your phone for remote access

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

[Install it yourself](INSTALL.en.md) · [Report a problem](https://github.com/NII-AI-Labs/personal-agent-live-in-TV/issues)
