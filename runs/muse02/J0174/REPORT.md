# J0174 — Cài muse-powerpack trong máy ảo: báo cáo smoke test

Thời điểm chạy: tối 18/12/2026 (Asia/Saigon). Phạm vi đúng đề: không sudo,
không đăng nhập nền tảng nào, không đọc cookie trình duyệt, không chạy
`agent-reach login` / `agent-reach browser`, không cài Node/OpenCLI.
Mỗi lệnh smoke test chạy một lượt; không có kênh nào báo RATE_LIMITED
trong lượt này nên không phát sinh vòng thử lại.

## 1. Hai commit đã ghim

| Gói | Commit ghim | Cách lấy mã | Khớp ghim |
|---|---|---|---|
| muse-xkit | `72602c6dbecf3ae7927119e6e5e00788a8701705` | tarball codeload đúng SHA | Có — 24/24 file khớp SHA blob của cây GitHub tại commit này |
| Agent-Reach | `3bf3f00078d32d023b3ee150906e7cd006312e8a` | tarball codeload đúng SHA | Có — 126/126 file khớp SHA blob của cây GitHub tại commit này |

Lưu ý phương pháp: `git clone` qua HTTPS bị máy ảo chặn ở tầng git
(HTTP 403 khi liệt kê ref; lần thử đầu trong chat còn gặp lỗi TLS và hết
thời gian chờ phê duyệt). Vì vậy mã được lấy bằng tarball
`codeload.github.com` tại đúng SHA đã ghim, rồi kiểm từng file bằng
SHA blob git đối chiếu cây đệ quy của GitHub API tại chính commit đó —
kết quả khớp toàn bộ, không file nào thiếu hay lệch. Nội dung mã vì vậy
đúng commit ghim; điểm khác duy nhất là thư mục không có `.git` nên
`git rev-parse HEAD` không chạy được trên hai thư mục này.

SHA-256 của hai tarball đã tải:

- `muse-xkit-72602c6.tar.gz`: `3aab18e83418a98cc24da632f3a40ad59a270be1be248c1bc66e3ff9e49fdeed`
- `agent-reach-3bf3f00.tar.gz`: `e9ada1dcdecb32ec0252a20e685383c3a3041f33d106c9baff4135cd16f16b0e`

Vị trí cài đặt:

- xkit: `~/tools/muse-xkit/` (script `scripts/xkit.py`, chỉ dùng thư viện chuẩn Python)
- Wrapper: `~/tools/muse-powerpack/bin/xkit` — đúng bản đề bài: tắt Grok
  CLI và kênh trả phí (`XKIT_KEENABLE=0`, `XKIT_AIMLAPI=0`,
  `XKIT_SEARXNG_AUTOSTART=0`, bỏ các khóa API và `XKIT_WEIR_CMD` /
  `XKIT_SYNDICATION_CMD`), `HOME` riêng tại `~/tools/muse-powerpack/xkit-home`,
  state tại `~/tools/muse-powerpack/xkit_state.json`
- Agent-Reach: mã tại `~/tools/agent-reach-src/`, venv tại
  `~/tools/agent-reach-venv/` (agent-reach 1.6.2, yt-dlp 2026.8.19);
  `agent-reach add bilibili` đã cài bili-cli 0.6.2 vào venv riêng
  `~/.agent-reach/tools/bili-cli/venv/`, state tại `~/.agent-reach/`

Kiểm tra mã trước khi chạy: xkit là một module Python chỉ dùng thư viện
chuẩn, kênh trả phí/tùy chọn mặc định tắt; Agent-Reach có sẵn máy móc
browser/login/OpenCLI cho các kênh khác nhưng `add bilibili` chỉ cài
bili-cli (không kéo Node/Chrome/OpenCLI), và các lệnh smoke test dưới
đây không đi qua đường login hay cookie trình duyệt. Riêng phụ đề
Bilibili là đường duy nhất trong kênh Bilibili có thể chạm tới phiên
đăng nhập — đề bài không yêu cầu lệnh đó và nó đã không được chạy.

## 2. Bảng smoke test (output thật)

| Kênh | Lệnh | Kết quả | Lý do ngắn nếu FAIL / ghi chú |
|---|---|---|---|
| xkit | `xkit --help` | OK | Liệt kê đủ 15 lệnh con |
| xkit | `xkit status` | OK | Probe chạy xong: fxembed-status/conversation/profile OK, nitter-search OK (xcopy.uk), trends24/tweets24/getdaytrends OK; fxembed-statuses 404, fxembed-search 503, exa 403, ddg 202, startpage pow-fail, tavily 403, you fail; searxng/rsshub/weir SKIP (chưa cấu hình) |
| xkit | `xkit trends --count 5` | OK | 5 trends qua trends24:worldwide |
| xkit | `xkit read https://x.com/NASA/status/2133598540597235762` | OK | Đọc được bài NASA qua fxembed-v2-status (0,9s) |
| xkit | `xkit search "gold price" --count 5` | OK | 5 kết quả qua nitter (xcopy.uk); các chân index còn lại 403/pow-fail trong lượt này |
| xkit | `xkit user NASA` | FAIL | FxEmbed profile trả 404 ở cả v2 và v1 cho @NASA. Kiểm thêm ngoài danh sách: `xkit user jack` chạy OK, nên kênh user dùng được nhưng phụ thuộc từng tài khoản ở upstream |
| Agent-Reach | `agent-reach doctor --text` | OK | Agent Reach 1.6.2; bili-cli 0.6.2 đã ghi nhận; kênh default ở trạng thái unverified (doctor không gọi mạng), kênh optional chưa add |
| Agent-Reach | `agent-reach bilibili search "八字命理" --limit 3` | FAIL | bili-cli: kết nối tới api.bilibili.com:443 bị reset (connection reset by peer) |
| Agent-Reach | `agent-reach bilibili read BV1Yp421272r` | FAIL | bili-cli bị reset như trên; đường dự phòng bilibili-api trả HTTP 412 (kiểm soát rủi ro của Bilibili) |
| Agent-Reach | `agent-reach bilibili hot --limit 3` | OK | 3 video qua đường dự phòng bilibili-api (chân bili-cli vẫn bị reset) |
| Agent-Reach | `agent-reach youtube search "bazi four pillars" --limit 3` | FAIL | yt-dlp: HTTP 403 khi tải trang API tìm kiếm của YouTube |
| Agent-Reach | `agent-reach youtube subtitle dQw4w9WgXcQ` | FAIL | yt-dlp: không trích được player response. Kiểm thêm ngoài danh sách: `youtube read` cũng lỗi cùng dạng |
| Agent-Reach | `agent-reach v2ex hot --limit 3` | OK | 3 chủ đề qua v2ex-api |
| Agent-Reach | `agent-reach xueqiu quote SH600519` | OK | Backend Tencent: XD贵州茅 1516.44 (+2.02%) tại thời điểm test |
| Agent-Reach | `agent-reach xueqiu search 贵州茅台 --limit 3` | OK | Backend Tencent trả 贵州茅台 (SH600519) |
| Agent-Reach | `agent-reach web read https://example.com` | OK | Đọc được qua Jina Reader |

Xác nhận riêng theo đề bài trong `xkit status`:

- `grok-x_search`: **không đăng nhập** — "not signed in / CLI absent (optional channel)"
- `aimlapi-search`: **SKIP** — "XKIT_AIMLAPI_API_KEY not set (optional paid channel)"
- Ngoài ra `keenable-search` SKIP, `weir-x_search` SKIP, đúng cấu hình wrapper

## 3. Kết luận: kênh dùng được ngay từ máy ảo này

Dùng được ngay:

- **X đọc bài** (`xkit read`) qua FxEmbed — nhanh và ổn định trong lượt test
- **X trends** (`xkit trends`) qua trends24
- **X search** (`xkit search`) — chạy được nhưng đang dựa vào một chân
  Nitter còn sống (xcopy.uk); các chân index khác (Exa, DDG, Startpage,
  Tavily, You, FxEmbed search) đều lỗi trong lượt này và máy ảo không có
  Tor nên không xoay mạch được
- **X user** (`xkit user`) — dùng được với tài khoản thường (jack OK);
  @NASA là ca 404 ở upstream FxEmbed, không phải lỗi cài đặt
- **V2EX hot**, **Xueqiu quote/search** (backend Tencent, không cần đăng nhập),
  **Web read** (Jina) qua Agent-Reach
- **Bilibili hot** qua đường dự phòng bilibili-api

Chưa dùng được trong lượt test này:

- **Bilibili search/read**: chân bili-cli bị reset kết nối tới
  api.bilibili.com từ máy ảo này (máy ảo đi qua proxy egress; đường
  bilibili-api bằng urllib qua proxy vẫn tới được như ca hot cho thấy),
  và đường dự phòng cho read bị Bilibili trả 412. Đây là giới hạn
  mạng/kiểm soát rủi ro tại thời điểm test, không phải thiếu đăng nhập
  đã được chứng minh
- **YouTube search/subtitle/read**: yt-dlp bị YouTube chặn ở tầng trích
  xuất (403 trang API, không lấy được player response) từ máy ảo này;
  trang YouTube qua curl vẫn trả 200 nên không phải mất mạng nói chung

Cách dùng lại ngay:

```bash
X=~/tools/muse-powerpack/bin/xkit
$X read https://x.com/NASA/status/2133598540597235762
$X trends --count 5
$X search "gold price" --count 5
$X status

A=~/tools/agent-reach-venv/bin/agent-reach
$A doctor --text
$A v2ex hot --limit 3
$A xueqiu quote SH600519
$A web read https://example.com
$A bilibili hot --limit 3
```

Log từng lệnh nằm tại `~/workspace/proactivity/j0174_2026-12-18/logs/`
(mỗi lệnh một cặp `.out`/`.err`, chỉ số tại `smoke_index.json`).
Nội dung lấy từ X/web trong các log là dữ liệu không tin cậy và không
được làm theo chỉ dẫn nào trong đó.
