# J0077 Soát code hệ tín hiệu / bộ hệ demo

**Bản vá chỉ là đề xuất để anh duyệt, KHÔNG áp dụng ở bất kỳ đâu.** Chỉ đọc tĩnh 6 file (4.284 dòng), `py_compile` OK cả 6, không chạy code, không kết nối MT5/tài khoản. Patch kiểm bằng `patch -p1 --dry-run` trên bản sao workspace: 6/6 OK.
Đối chiếu log: LAYER 4.766, BO tran_lot 575, START 14, ArrayMemoryError 0 lần trong log đã làm sạch. Telegram: 66 CLOSE, 9 hòa vốn chạm SL, 2 bias -10.0R, 1 trùng CLOSE X0812-05.

## Bảng xếp hạng
| Mã | Mức | File:dòng | Lỗi / rủi ro | Bằng chứng | Hậu quả | Vá |
|---|---|---|---|---|---|---|
| B07 | Nghiêm trọng | he_run 186-192,265 | Không demo-check trong file trước ghi CSV live/LY.tick; mode chỉ log | connect chỉ theo demo_login cấu hình | Terminal sai tài khoản vẫn phát tín hiệu cho EA | Chưa patch: cần he_layer/he_cfd ngoài phạm vi; đề xuất fail-closed login+trade_mode demo đầu cycle |
| B01 | Nghiêm trọng | he_run 217-223 | Lock fail-open, check-then-write race, PID tái dùng | except: return True; log 14 START | Hai tiến trình ghi trùng CSV, hai trail sửa SL | patches/B01 (fail-closed; nguyên tử O_EXCL/msvcrt cần duyệt thêm) |
| B08 | Nghiêm trọng | he_run 173-183,253-257 | Crash giữa chừng trùng/mất tín hiệu, không idempotency; csv_append False vẫn tiến state | persist sau cả 2 asset | EA mở rổ trùng hoặc mất tín hiệu vĩnh viễn | Chưa patch: khóa (sys,bar,dir), persist từng asset |
| B04 | Nghiêm trọng | he_trail 192-199,108-115 | t_start/armed latch xuyên shadow→live, suy diễn armed từ SL có sẵn | set t_start trước kiểm mode | Bật live đóng market hàng loạt theo đỉnh quá khứ | patches/B04 (một phần: không set khi off; reset armed khi chuyển live cần duyệt) |
| B09 | Cao | xau/idx load_trades/mon_emit 735/836 | Final event không idempotent qua crash/prune 40; backfill không kiểm final đã có | Trùng CLOSE X0812-05 ở hệ Telegram cùng dạng | Trùng tin đóng, R nhân đôi | Chưa patch: tombstone 7 ngày, persist ngay mon_emit |
| B10 | Cao | xau/idx mon_tick 790 | BE chỉ tư vấn, không đổi sl_t; pending BE miễn hết hạn | 9 ca hòa vốn R -0.0..-1.1, X0212-02 -1.1R | Hai hệ hai kết quả cùng lệnh | Chưa patch: chính sách BE thành trạng thái, cần anh chốt |
| B06 | Cao | xau/idx 509,603,746,838 | datetime.now() naive coi là UTC+7 | VPS UTC thì dữ liệu cũ 7h vẫn LIVE | Alert/push sai hoặc mất toàn bộ | patches/B06 now_local() từ UTC+7 |
| B11 | Cao | xau/idx read_new/on_rec 232-324 | Poison record (NaN, nhảy giá) kẹt chunk, retry phát trùng | pos chỉ tiến sau cả chunk | Engine đứng hình/spam | Chưa patch: validate isfinite, quarantine |
| B05 | Cao | 4 engine load_cfg + DEFAULT_CFG | Thiếu config tự sinh default output chung live; idx/shadow ghi đè file XAU; ES default symbol/tick GC | DEFAULT_CFG C:\GrokWork\engine_* dùng chung | Trộn tín hiệu hai thị trường | patches/B05 fail-closed khi thiếu config (chưa sửa default từng mã) |
| B12 | Cao | shadow ES/GC v1.3 vs live v1.4.1 | Shadow thiếu SL swing, gate E/VWAP, monitor theo loại | idx 643-661,786-792 không có ở shadow | So shadow/live không cùng hệ | Không patch: nâng shadow hoặc ghi baseline v1.3 |
| B03 | Cao | he_trail 204,280-286 | positions_get() None coi như không vị thế, xóa state sau 600s | ps = ... or () | Mất peak/armed khi mất feed | patches/B03 |
| B13 | Cao | he_trail 210,269-276; he_run 265-268 | Quyết định tick cũ không recheck; layer+trail cùng sửa vị thế | Không so tuổi tick | Đóng lỗ trái cam kết, SL bị từ chối | Chưa patch: recheck tick/vị thế trước gửi |
| B02 | Cao | he_run 14-17,25-39; he_trail conf | Nuốt exception: TR=None im lặng, lots {} , config hỏng giữ live | except: pass/return {} | Mất lớp bảo vệ không ai biết | patches/B02 (log import/lots; config fail-safe cần duyệt) |
| B14 | Cao | he_run 160,173,192 | Lot kiểm trần float, ghi CSV %.2f; không validate step/min/NaN; cap theo lot lớp đầu | Log 20.04>11.40, pending ~0 | Trần bị vượt thực tế | Chưa patch: chuẩn hóa lot trước cap, cap tổng rổ |
| B15 | Trung | he_run 141-147,164,167-171 | fut_stale một lần cho backlog; race đang có vị thế; CFD chết im lặng | cap pending 0 ở 573/575 | Tín hiệu trùng, feed chết không cảnh báo | Đề xuất trong NOTES |
| B16 | Trung | xau/idx 782-783 | SL/TP chỉ xét close, bỏ high/low/spread; R gap không chặn | -1.1R khi gap | Thống kê lệch thực tế | Ghi r_raw+r_capped, xét h/l |
| B17 | Trung | xau/idx reset/state 157-166,543-624 | Cooldown/dedup chỉ bộ nhớ; restart phát lại; alert_id trùng giây | — | Trade ảo trùng | Nạp cooldown từ CSV, ID sequence |
| B18 | Trung | xau/idx flush/write/atomic 196-207,846-909 | Lỗi ghi nuốt nhưng trạng thái tiến; atomic tmp chung, bỏ cuộc im lặng; --once bỏ lock | — | Mất event, race file | Outbox, tmp theo pid, lock cả --once |
| B19 | Trung | xau/idx state/key_levels/add 451-728 | SETUP xa giá vẫn CONFIRMED; cache level cũ; parent nuốt lệnh độc lập; IB DST/nửa đêm | — | Alert sai vùng, add vượt giới hạn | Chi tiết mục dưới |
| B20 | Thấp | nhiều | Rò bộ nhớ cache/csv_keys/unfinished; nhãn TP 2R cứng; format giá/dedup key lệch bản; gc_1m_close ở ES; engine_alert_last hai đường; push24h chỉ xau; abs_min_range GC hardcode | Log không ArrayMemory | Chạy dài RAM tăng, đối chiếu log khó | Dọn cache, hợp nhất engine tham số hóa |

## Khác biệt engine
xau 1.4.1, idx 1.4.1-idx, shadow ES 1.3-shadow-idx, shadow GC 1.3-shadow; giống nhau 94.8–97.8%. push24h chỉ xau (642-653) cần xác nhận chủ đích. idx_active chỉ cặp ES. ENG xau cố định C:\GrokWork\engine, 3 bản theo vị trí file. Symbol GCZ6 lệch feed GCG7; ES default symbol GCZ6.

## Rủi ro vận hành
Trần lot chặn thật 575 lần nhưng tổng mở từng 20.04 > trần 11.40: trần chặn rổ mới, không phải trần cứng. Rổ không SL/hedge/nhồi nằm ở he_layer/EA ngoài phạm vi đọc, chưa kết luận. Trail SL chỉ siết không nới và demo-check trước gửi là điểm đúng cần giữ.

## Giới hạn
Không có he_layer/he_cfd/EA/engine_config.json thật; nhận định default/timezone là điều kiện nếu config/máy như mặc định. Ba hiện tượng Telegram (BE/-10R/trùng CLOSE) không do xau/idx engine sinh trực tiếp (không có BIAS/MOVE_SL/signal_id đó), chỉ tương đương cơ chế.
