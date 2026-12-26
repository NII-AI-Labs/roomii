# Roomii 固定入口

在盒子的本地工作台打开「设置 → 远程访问」，勾选「使用 NII 固定入口」。用系统浏览器打开完整链接或扫描二维码。**保存包含 `#` 及其后设备标识的完整链接**，工作台的临时域名可能随隧道重连而改变。

打开完整固定入口或从已绑定的桌面图标启动，Roomii 会自动查找盒子并核对设备身份。验证通过后自动打开工作台。登录仍然有效时可直接使用，否则请在工作台输入设备访问码。cpolar 换址后仍可从同一个入口进入。

连接期间点右上角「取消连接」，或在工作台选择「返回 Roomii」，就能留在 Roomii 页管理固定入口。再次连接时，点「打开工作台」或在标志上左右滑动。

## 在家扫码

首次网页配网时，先连盒子热点，用手机相机扫交付卡上的「网页配网码」。也可以提前打开本站 `/go/` 的「扫码添加设备」，展开「新盒子还没联网？设置家庭 Wi-Fi」。连接热点后点「已连接热点，打开配网页」。网页识别到配网码时也会展开说明，只有用户点击后才会打开盒子设置页。这个通用地址不会保存为设备。请在配网页核对证书指纹后输入六位管理码。

手机连接家庭网络后，访问本站的 `/go/`，点「扫码添加设备」。可以扫描交付卡上的「设备码」或配网页上的工作台二维码，也能从相册选择二维码图片。识别在本机进行。核对地址后，点「保存并使用」，浏览器会直接打开盒子。局域网使用 HTTP，仅限可信网络。网页保留一个本地快捷入口，与 NII 固定入口分开管理。当地网络不支持 `.local` 解析时，可从配网页获取当前 IP。

扫码使用随入口提供的 jsQR 1.4.0，源自 [jsQR](https://github.com/cozmo/jsQR) 的 npm 包，经压缩后使用，[Apache 2.0 许可](web/jsQR.LICENSE.txt)。部署时请同步整个 web 目录。

## 安装到桌面

在 Roomii 页或解锁页选择「安装到桌面」。已经进入工作台时，打开左上角菜单，选择侧栏的「安装」，也可以到「设置 → 远程访问」选择「安装到桌面」。安装说明会覆盖在当前工作台上，关闭后可以继续输入。支持直接安装时，点击「安装 Roomii」并确认。也可以按页面提示使用浏览器菜单。

- iPhone 和 iPad 用户可先复制固定入口，在 Safari 分享菜单中选择「添加到主屏幕」，如有「作为网页 App 打开」请保持开启。
- 安卓设备可在 Chrome 中选择「添加到主屏幕」或「安装应用」。小米手机若未出现图标，请检查 Chrome 的「创建桌面快捷方式」权限并重试。电脑可使用 Chrome、Edge 的安装按钮，或在 Mac 的 Safari 中添加到程序坞。
- 桌面应用只在本机记住一个设备标识。部分系统将应用和浏览器的数据分开，首次启动若看到「连接你的盒子」，请粘贴完整的 NII 固定入口并保存。要更换或忘记盒子，请打开「管理设备」。

使用系统浏览器打开固定入口或从桌面启动 Roomii，支持内嵌的盒子都会在 Roomii 内打开工作台。可以在解锁页或工作台的「设置 → 远程访问」中选择「返回 Roomii」。返回 Roomii 会关闭当前工作台视图，保留登录状态。在共用设备上请使用「退出登录」。

浏览器无法保持内嵌登录时，Roomii 页会先提供「安装到桌面」和「直接打开工作台」两种选择。旧盒子和无法内嵌的桌面应用仍可跳转到独立工作台，系统可能显示临时地址栏。直接访问临时网址时只能使用工作台。要安装 Roomii，请从固定入口进入。首次切换打开方式可能需要重新解锁。

入口的静态资源缓存完成后，断网也能打开 Roomii 页。远程连接仍需联网。入口不会缓存解析结果、临时地址、访问码或工作台数据。

## 排查从桌面打开时的空屏

点「取消连接」或从工作台返回 Roomii，打开「管理设备 → 启动诊断 → 开启启动诊断」。切到后台前记下时间。再次打开如果一直空屏，可先用系统返回键退出 Roomii，再点桌面图标。回到「启动诊断」查看对应时段，也可手动复制记录。

诊断默认关闭。开启后仅在当前浏览器本机记录时间和阶段，包括入口文件请求、页面启动、进入前后台和工作台响应。不保存网址、设备标识、访问码或对话，不上传。页面最多保留 100 条，支持离线服务的浏览器还会另存最近 60 条请求阶段，合并显示最近 120 条。24 小时后停止记录，下次访问时清除。点「停止并清除」或「忘记本机入口」可提前清除。

如果对应时段没有新记录，可能是浏览器没有唤醒网页，也可能是离线服务尚未接管或本机存储受限。绘制回调只代表网页收到了绘制机会。确认渲染进程是否被系统回收需要查看手机系统日志。

## 在手机上输入和下载

从安卓、iPhone 或 iPad 桌面打开 Roomii 时，入口页根据系统窗口、可视区域和贴底键盘的实际边界调整工作台。收起键盘后，即使光标仍在输入框里，工作台也会跟随可见区域恢复。成功发送消息后会结束本次输入。若系统浏览器完全不提供键盘或窗口尺寸变化，Roomii 保留系统原生避让行为。

在手机内嵌工作台中选择文件或导出成果，等「保存文件」显示文件名后点「下载文件」。若系统未开始下载，可以点「用浏览器下载」。下载链接限当前文件，约 2 分钟后失效，退出登录后立即失效。请勿转发。过期后可点「重新获取」。

## 远程访问与隐私

无需注册 NII 账号。远程访问默认关闭。首次配置时已勾选固定入口，可在提交前取消。已有设备升级后不会自动登记。只使用局域网或 cpolar 直连时无需部署本服务。启用后，持有链接的人可以查询当前隧道地址，仍需设备访问码才能解锁。请妥善保管链接，只在核验通过后显示的工作台解锁页输入设备访问码。

- 盒子在本地生成一对 P-256 密钥。链接标识取自未压缩公钥 SHA-256 的前 16 字节，使用无填充的 base64url 编码。
- 盒子连接、换址时和在线期间每隔约 5 分钟向 `/go/api/update` 发送公钥、当前 HTTPS 地址、时间戳和签名。登记服务仅接受 cpolar.cn、cpolar.top 下的子域名。它不需要设备访问码、私钥、cpolar 令牌或工作台内容。
- 首次打开或刷新有效入口、保存新设备标识、手动连接或重试时，入口页通过 `/go/api/resolve` 查询标识对应的地址。浏览器核对公钥指纹，再向隧道发送一次性随机挑战，验证盒子对挑战和当前地址的签名。验证通过后浏览器打开工作台，工作台流量直接经过 cpolar。
- 支持内嵌的入口会先在受限的 iframe 内检测分区 Cookie 是否可用。解锁表单和会话由盒子提供。入口只接收就绪、断连、重新测量窗口、安装和返回等界面信号，不接收访问码、会话或聊天内容。盒子只允许已配置的入口来源嵌入专用工作台页面。
- 在后台首次加载的入口等到前台可见才会连接。取消、主动返回 Roomii 或浏览器回退时不会自动重新进入工作台。编辑中的固定入口和已打开的工作台在切回前台时会继续保留。
- 切回前台时，Roomii 会检查工作台能否响应。工作台正常或网络短暂断开时保留当前页面和草稿。如果工作台连续两次没有响应，或报告画面加载失败，Roomii 会重新查找和验证盒子，自动尝试重新打开一次。仍未恢复时可点击「重新连接」。此功能需要入口页和盒子都更新到 rc.35 或更高版本。
- 恢复联网或工作台报告断连后，入口会按需重新查找和验证地址。更换地址或重建失效页面时可能需要重新解锁，尚未发送的内容也可能丢失。
- 停止隧道或关闭入口时盒子会尝试撤销登记。意外断网后最多 15 分钟停止解析。重新启用可沿用原链接。重置入口或清除配置将丢弃旧身份，旧链接不能再通过盒子校验。请勿将同一台设备的私钥复制到多台设备。
- NII 暂时不可用时仍可使用本地工作台或当前 cpolar 地址。盒子会自动重试。若一直提示时间异常，请检查服务器和盒子的系统时间是否同步。

## GitHub Star 邀请

入口页底部有一个可选链接，点击后在新标签页打开 [Roomii 仓库](https://github.com/NII-AI-Labs/roomii)。点击仓库的 Star 即可支持项目。连接工作台无需登录 GitHub，也不检查用户是否点过 Star。链接不会携带固定入口、设备标识或来源地址。

独立的定时任务每 30 分钟读取一次 GitHub 公开数据。浏览器只向入口站点获取 Star 数和更新时间。读取失败或缓存超过 24 小时时只保留链接。设备登记服务仍然只允许本机网络访问。

## 自行部署

以下示例使用 Ubuntu、systemd 和 Caddy。需要一个受信任的 HTTPS 站点。请在本目录运行，先检查测试结果。只将 `web` 子目录作为网页根目录。

```sh
sudo apt-get install python3-cryptography
python3 -B test_registry.py -v
sudo install -d -m 755 /opt/nii-entry/current/web
sudo install -m 644 registry.py /opt/nii-entry/current/
sudo install -m 644 web/* /opt/nii-entry/current/web/
sudo install -m 644 nii-entry.service /etc/systemd/system/
sudo install -m 644 nii-entry.caddy /etc/caddy/
sudo systemctl daemon-reload
sudo systemctl enable --now nii-entry.service
curl -fsS http://127.0.0.1:18463/go/api/health
```

在 Caddyfile 对应站点内加入 `import /etc/caddy/nii-entry.caddy`，将原站点的通用路由放在兜底 `handle` 中。确保其他内容安全策略不覆盖 `/go/*`。检查后再加载。

```sh
sudo caddy validate --config /etc/caddy/Caddyfile
sudo systemctl reload caddy
curl -fsS https://your-domain.example/go/api/health
```

如需显示 Star 数，在支持 systemd 的服务器上运行下列命令。切换入口版本目录时，请在新版本的 `web` 目录中也创建这个符号链接。定时任务只写自己的运行目录，无需 GitHub 令牌。

```sh
python3 -B -m unittest test_stars
getent passwd nii-entry-stars >/dev/null || sudo useradd --system --no-create-home --shell /usr/sbin/nologin nii-entry-stars
sudo install -m 644 refresh_stars.py /opt/nii-entry/current/
sudo install -m 644 nii-entry-stars.service nii-entry-stars.timer /etc/systemd/system/
sudo ln -sfn /run/nii-entry-stars/stars.json /opt/nii-entry/current/web/stars.json
sudo systemctl daemon-reload
sudo systemctl enable --now nii-entry-stars.timer
sudo systemctl start nii-entry-stars.service
curl -fsS https://your-domain.example/go/stars.json
```

请保留 `/go/` 路径、站点配置中的 `manifest-src 'self'`、`worker-src 'self'` 和限定 cpolar HTTPS 子域名的 `frame-src`。仅替换静态文件会导致旧的内容安全策略拦截内嵌页面。部署新版静态资源时同步更新 `web/sw.js` 中的缓存版本及文件清单。离线缓存只覆盖入口页面及其静态资源。已安装的 Roomii 启动时优先从网络读取入口页面、样式、脚本和 Roomii 图案。如果某项启动请求超过 350 毫秒仍未完成，且本机已有对应缓存，Roomii 会使用缓存。地址查询、设备验证和工作台内容不会进入缓存。

在盒子的 `/etc/rk-personal-agent/runtime.env` 中配置 `NII_ENTRY_ORIGIN=https://your-domain.example`，替换为实际站点，不含路径和末尾斜杠。在空闲时重启 `rk-personal-agent.service`，再启用固定入口。切换站点前先关闭当前入口，切换后重新复制链接。

服务只监听本机回环端口，SQLite 数据保存在 `/var/lib/nii-entry`。Caddy 覆写来源地址用于限流。不要记录 API 请求正文和标识。请仅在自己信任的站点上提供入口页面。
