# Install Roomii Community Edition on RK3528

[Home](README.en.md) · [中文](INSTALL.md) / **English**

> **Already installed?** Follow the [four-step setup guide](GUIDE.en.md). You can then [connect a messaging channel or open the workspace remotely](GUIDE.en.md#internet).

## Prepare the box

Use ARM64 Linux with systemd, `DynamicUser`, `LoadCredential` and unprivileged user namespaces. Check that `uname -m` returns `aarch64`. The installer creates a separate service on the box. It does not flash firmware or replace Android.

For an upgrade, wait for active tasks to finish, back up your data and configuration first. Store backups securely because they contain keys. Expect a short interruption while the service restarts.

On Debian or Armbian, these packages cover common system dependencies. The AI browser uses full Chromium. Boxes without a display start an Xvfb virtual display on demand, so no monitor is needed. Presentation layout checks use LibreOffice Impress. Package names may vary by distribution.

```sh
sudo apt-get update
sudo apt-get install -y ca-certificates openssl bubblewrap util-linux curl git ffmpeg fonts-noto-cjk chromium xvfb xauth libreoffice-impress
```

Use the full package for your first install. It includes ARM64 Node.js, Python and pinned Python dependencies. A slim package requires an existing compatible environment with Node.js 22.16 or later.

## Verify and install

The [official GitHub prerelease](https://github.com/NII-AI-Labs/roomii/releases/tag/v0.3.0-rc.97) and [Shanghai mirror](https://huanneiquan-pub.oss-cn-shanghai.aliyuncs.com/releases/aladdin-community/v0.3.0-rc.97/aladdin-install.sh) provide identical files. You can install without Git or a GitHub account. Run these commands in a new folder. Check the installer hash against this trusted guide before running it. OpenSSL 3 is required.

```sh
pkg=aladdin-install.sh
curl -fL --connect-timeout 10 --max-time 40 -o "$pkg" https://huanneiquan-pub.oss-cn-shanghai.aliyuncs.com/releases/aladdin-community/v0.3.0-rc.97/$pkg ||
  curl -fL --connect-timeout 10 --max-time 40 -o "$pkg" https://github.com/NII-AI-Labs/roomii/releases/download/v0.3.0-rc.97/$pkg
echo 'e816bbd0386e29d5d2858b5030146d4dd40b793abf60fd5d82b1216356863797  aladdin-install.sh' | sha256sum -c - &&
  bash aladdin-install.sh
```

The script tries OSS, then GitHub on a failed download or verification. Use `bash aladdin-install.sh github` to force GitHub. For an offline install with system dependencies already installed, copy all four files below into one folder. Verify the script hash above, then run `bash aladdin-install.sh --offline`. Stop on any error. Read the license with `bash aladdin-install.sh --license`.

[`aladdin-install.sh`](https://huanneiquan-pub.oss-cn-shanghai.aliyuncs.com/releases/aladdin-community/v0.3.0-rc.97/aladdin-install.sh) · [`personal-agent-rk3528-full.tgz`](https://huanneiquan-pub.oss-cn-shanghai.aliyuncs.com/releases/aladdin-community/v0.3.0-rc.97/personal-agent-rk3528-full.tgz) · [`personal-agent-rk3528-full.tgz.sha256`](https://huanneiquan-pub.oss-cn-shanghai.aliyuncs.com/releases/aladdin-community/v0.3.0-rc.97/personal-agent-rk3528-full.tgz.sha256) · [`personal-agent-rk3528-full.tgz.sig`](https://huanneiquan-pub.oss-cn-shanghai.aliyuncs.com/releases/aladdin-community/v0.3.0-rc.97/personal-agent-rk3528-full.tgz.sig)

Continue only if verification succeeds and you accept the [personal use license](PERSONAL-LICENSE.txt) (Chinese). The app is free for personal, noncommercial use. Internal business use, paid deployment, commercial delivery and sales of preinstalled devices require separate permission.

Ensure there is enough space in `/var/tmp` and `/opt`. The installer verifies the signature again before extraction and stops if verification fails.

```sh
sudo bash aladdin-install.sh --install --accept-license
systemctl is-active rk-personal-agent
curl --noproxy '*' http://127.0.0.1:8787/health
```

The service should report `active` and the health endpoint should return `{"ok":true}`. The application lives in `/opt/rk-personal-agent/current`, alongside `VERSION`, `PERSONAL-LICENSE.txt` and `licenses/THIRD-PARTY.md`. Data lives in `/var/lib/rk-personal-agent`. Upgrades preserve data and configuration and reuse a compatible Python environment without automatically removing existing libraries.

## Application updates

**Before the first upgrade to rc.36 or later on a box without a display**, install the AI browser dependencies. Both online and offline application updates leave system packages unchanged.

```sh
sudo apt-get update
sudo apt-get install -y chromium xvfb xauth
```

If `BROWSER_PATH` points to `headless_shell` or `chrome-headless-shell`, you can keep that setting for exports. The AI browser skips these binaries and looks for a full system installation of Chromium. For a custom installation, set `BROWSER_PATH` in `/etc/rk-personal-agent/runtime.env` to the absolute path of the full browser. The service reads this setting when it restarts during the update.

From rc.9, go to **Settings → Device → Application updates** on the local network. Check for updates to query the signed preview feed, download the package, then confirm the restart. No periodic checks or forced installs. To update offline, download [the application package](https://huanneiquan-pub.oss-cn-shanghai.aliyuncs.com/releases/aladdin-community/v0.3.0-rc.97/aladdin-rk3528.pa-update) for a **newer** version from its release, then choose **Upload offline package**. This package upgrades rc.9 through rc.96 to rc.97.

Devices on rc.95 and rc.96 can update directly to rc.97. If the Android app cannot find the device, open its local IP address on port 8787 in a browser. The setup page on the device hotspot shows the local address. Your device ID and pairing stay the same.

Both paths verify the signature and SHA-256. Installation waits for you to retry if a task is pending. Keep the device powered. The service restores the previous application if the new one fails its startup check. This does not restore database changes. Updates leave firmware, network settings, Node and Python alone. Remote sessions cannot install updates.

## Open the workspace

On standard Linux, the service listens on loopback by default. On your computer, replace the username and LAN address in the following SSH command with your own.

```sh
ssh -L 18787:127.0.0.1:8787 username@box-lan-address
```

Keep the connection open and visit the [local workspace](http://127.0.0.1:18787/). Fresh installations use the initial access code `12345`. **Change it immediately** under Settings → Device (设置 → 设备) before allowing LAN access. The local and remote workspaces use the same device access code. The network setup code stays separate. New codes accept 5 to 64 characters, including letters, numbers, Chinese characters and symbols. They are case-sensitive and cannot start or end with whitespace.

For phone access, check the box’s address with `ip -br -4 addr`. Set `HOST` in `/etc/rk-personal-agent/runtime.env` to the box’s LAN address, leave `PORT` at `8787` and run `sudo systemctl restart rk-personal-agent`. LAN access uses HTTP. Restrict it to trusted networks and keep the port off the public internet.

## Wi-Fi setup

The built-in setup page requires compatible firmware with a hotspot service, network control service and management certificate. The installer skips integration when the required services are absent. On standard Linux, use your system’s network tools.

On compatible devices, join the setup hotspot (default name `Personal-Agent`). Open [device setup](https://192.168.4.1/) and enter the device management code to configure home Wi-Fi. The page shows the workspace URL and QR code. Switch your phone back to the same home network before opening the workspace. Return to the setup page if your router assigns a different address. The setup hotspot serves device settings only.

If you have configured a tunnel, unlock the setup page to find your NII bookmark and the current cpolar URL under **公网访问**. You can save the Roomii page to your home screen. Copy the link before leaving the management hotspot, then open it on mobile data. The temporary address disappears when the tunnel disconnects.

Older provisioning services need a one-time upgrade with the full installer for rc.25 or later. Subsequent signed application packages include the setup page assets.

## Connect your model

Open **More → Settings → Model services**. [Sign in to an installed CLI or configure an API](GUIDE.en.md#model). With DeepSeek, enter your API key. For an OpenAI-compatible service, provide the base URL and any required key, then choose or enter a model ID.

<a id="cli"></a>

### CLI components for self-hosting

New Roomii devices ship with five CLIs. The full package provides Roomii, Node.js and Python. Neither the full package nor an application update installs the separate third-party CLIs. An API works without them. If a CLI is missing, check these paths on the device. A CLI installed in a personal shell may be invisible to the system service.

| CLI | Expected files under `/opt/rk-personal-agent/extra/` |
| --- | --- |
| Codex | `codex/bin/codex` + `codex/bin/codex-code-mode-host` |
| Claude Code | `claude/bin/claude` + `claude/node_modules/@anthropic-ai/claude-agent-sdk/sdk.mjs` |
| Antigravity | `antigravity/bin/agy` |
| WorkBuddy | `workbuddy/node_modules/@tencent-ai/agent-sdk/` (SDK and bundled CodeBuddy CLI) |
| Doubao | `doubao/bin/doubao` (experimental third-party ARM64 port with Roomii integration) |

Use trusted, compatible builds and their required dependencies. The paths above describe how Roomii locates the components. An executable alone may be insufficient. Restart the workspace when idle after installation. Only authorize tools and providers you trust with project files and commands.

Image generation and speech recognition have separate settings. Text-to-speech uses edge-tts and sends the selected text to Microsoft when enabled.

Models, chat channels, external tools and remote access may transmit relevant data and incur fees. Review each service before enabling it. The workspace requires no platform account or online activation. Optional cpolar remote access is off by default. Change the initial device access code locally before configuring your cpolar token. The old remote password no longer works after this update. Devices still using the initial code retain their tunnel settings with remote access off. Change the code, then re-enable remote access. The app downloads the client on demand and routes remote traffic through the third-party service.

The first time you set up cpolar under **Settings → Remote access**, the optional [NII entry](entry/README.md) is selected so you get both a stable bookmark and the current tunnel URL. Uncheck it before connecting to use cpolar alone. Existing installations can enable it manually. No NII account is required. The box registers its public key and current cpolar URL with the directory. Your access code and tunnel token stay off the directory. Bookmark the full link copied from Settings. After cpolar rotates the address, reopen the bookmark and unlock the box. Replace the bookmark if you reset the entry.

## Diagnostics and shutdown

```sh
systemctl status rk-personal-agent
sudo journalctl -u rk-personal-agent -n 60 --no-pager
sudo systemctl disable --now rk-personal-agent
```

The last command stops the service, interrupts current work and disables automatic startup. Remove keys, passwords, conversations and private network details before sharing logs.
