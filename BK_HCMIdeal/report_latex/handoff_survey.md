# Handoff — điền số liệu khảo sát vào báo cáo

File báo cáo: `report_latex/report.tex` (build: `latexmk -xelatex report.tex`).
Mọi số liệu trong báo cáo đang là placeholder in đỏ dạng `[ID]`. Mỗi ID có **một giá trị duy nhất**,
phải điền giống nhau ở mọi chỗ xuất hiện; giá trị gốc khai báo tại **Phụ lục 2** (Bảng 1).

## 1. Phiếu khảo sát thật

- Tên: *Thực trạng ý thức dân chủ của sinh viên Trường Đại học Bách khoa -- ĐHQG-HCM hiện nay*.
- Link: `https://docs.google.com/forms/d/e/1FAIpQLSfjykKoVX5LnZfxBaCBbQE112ObvnJG8UjmyTrpjJunDR9vOw/viewform`
  (link rút gọn `forms.gle/GXQd6QdV5mH9FV7eA` hiện trả về 404 — dùng link đầy đủ khi trích dẫn).
- 8 câu hỏi: câu 1 Họ tên, câu 2 MSSV (bảo mật thông tin, không ẩn danh), câu 3–7 trắc nghiệm,
  câu 4 trả lời ngắn tự luận, câu 8 bảng Likert 8 nhận định `S1`–`S8` × 5 mức.
- **Chỉ câu 3, 5, 6, 7 và câu 8 được lượng hóa.** Câu 4 chỉ dùng minh họa (trích dẫn nguyên văn,
  không tính %, không có placeholder).

## 2. Quy tắc lấy số liệu

| Loại | Cách tính |
|---|---|
| Tỉ lệ câu 3/5/6/7 | `số phiếu chọn phương án / N × 100`, làm tròn 1 số lẻ (dấu phẩy thập phân kiểu Việt: `37,5`) |
| Tổng mỗi câu hỏi | `P_Q3_TX + P_Q3_TT + P_Q3_KB = 100`; `P_Q5_* = 100`; `P_Q6_* = 100`; `P_Q7_* = 100` |
| Điểm trung bình `DT_Si` | trung bình cộng mã mức 1–5 của `Si`, 2 số lẻ (`3,42`) |
| Tỉ lệ `P_Si` | tỉ lệ chọn **Đồng ý + Hoàn toàn đồng ý** (mức 4 và 5) cho `Si`, 1 số lẻ |
| Thang Likert | 1 = Rất không đồng ý, 2 = Không đồng ý, 3 = Phân vân, 4 = Đồng ý, 5 = Hoàn toàn đồng ý |
| `N` | số ý kiến **hợp lệ** (loaị trừ phiếu trống/phát biểu không hợp lệ) |

## 3. Bảng điền

Điền vào cột "Giá trị". Giá trị này phải được viết vào Phụ lục 2 trong báo cáo, và placeholder
`[ID]` trong báo cáo phải hiển thị đúng giá trị đó.

| ID | Nội dung | Định dạng | Giá trị |
|---|---|---|---|
| `KS_BAT_DAU` | ngày phát phiếu | `dd/mm/yyyy` |  |
| `KS_KET_THUC` | ngày khóa phiếu | `dd/mm/yyyy` |  |
| `KS_NGAY_TC` | ngày truy cập link ở mục 10 Tài liệu tham khảo | `dd/mm/yyyy` |  |
| `N` | số ý kiến hợp lệ | số nguyên |  |
| `P_Q3_TX` | câu 3 -- Thường xuyên | `%` |  |
| `P_Q3_TT` | câu 3 -- Thi thoảng | `%` |  |
| `P_Q3_KB` | câu 3 -- Không bao giờ | `%` |  |
| `P_Q5_LUON` | câu 5 -- Luôn luôn | `%` |  |
| `P_Q5_BOSOT` | câu 5 -- Có những bỏ sót | `%` |  |
| `P_Q5_KO` | câu 5 -- Không tham gia | `%` |  |
| `P_Q6_KT` | câu 6 -- Góp ý qua kênh chính thống của trường | `%` |  |
| `P_Q6_CF` | câu 6 -- Đăng bài lên các group confession | `%` |  |
| `P_Q6_IM` | câu 6 -- Im lặng | `%` |  |
| `P_Q7_RAT` | câu 7 -- Rất lắng nghe | `%` |  |
| `P_Q7_BT` | câu 7 -- Bình thường | `%` |  |
| `P_Q7_CHUA` | câu 7 -- Chưa thực sự lắng nghe | `%` |  |
| `DT_S1` | câu 8 `S1`: điểm trung bình thang 5 | 2 số lẻ |  |
| `P_S1` | câu 8 `S1`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |
| `DT_S2` | câu 8 `S2`: điểm trung bình | 2 số lẻ |  |
| `P_S2` | câu 8 `S2`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |
| `DT_S3` | câu 8 `S3`: điểm trung bình | 2 số lẻ |  |
| `P_S3` | câu 8 `S3`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |
| `DT_S4` | câu 8 `S4`: điểm trung bình | 2 số lẻ |  |
| `P_S4` | câu 8 `S4`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |
| `DT_S5` | câu 8 `S5`: điểm trung bình | 2 số lẻ |  |
| `P_S5` | câu 8 `S5`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |
| `DT_S6` | câu 8 `S6`: điểm trung bình | 2 số lẻ |  |
| `P_S6` | câu 8 `S6`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |
| `DT_S7` | câu 8 `S7`: điểm trung bình | 2 số lẻ |  |
| `P_S7` | câu 8 `S7`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |
| `DT_S8` | câu 8 `S8`: điểm trung bình | 2 số lẻ |  |
| `P_S8` | câu 8 `S8`: % Đồng ý + Hoàn toàn đồng ý | `%` |  |

## 4. Các nhận định `S1`–`S8` (nguyên văn từ phiếu)

1. `S1`: Sinh viên Trường Đại học Bách khoa luôn được tạo điều kiện thuận lợi để thể hiện ý kiến,
   nguyện vọng của mình trong các hoạt động học tập và sinh hoạt tại Trường.
2. `S2`: Tôi chủ động tham gia đóng góp ý kiến khi Nhà trường/Khoa tổ chức các buổi đối thoại sinh
   viên, lấy ý kiến khảo sát môn học hoặc các cuộc họp lớp.
3. `S3`: Việc thực hành dân chủ trong sinh viên hiện nay vẫn còn mang tính hình thức, nhiều sinh viên
   có tâm lý e ngại hoặc thụ động không dám thể hiện quan điểm cá nhân.
4. `S4`: Quyền dân chủ phải luôn đi liền với kỷ cương, trách nhiệm và tôn trọng pháp luật/quy định
   của Nhà trường (tránh tự do tùy tiện).
5. `S5`: Việc học tập môn Tư tưởng Hồ Chí Minh giúp tôi nâng cao rõ rệt nhận thức và trách nhiệm thực
   hành dân chủ trong môi trường đại học và xã hội.
6. `S6`: Các phản ánh, góp ý của sinh viên Bách khoa (qua các kênh tiếp nhận của Trường/Khoa/Đoàn --
   Hội) luôn được các đơn vị chức năng phản hồi minh bạch và giải quyết kịp thời.
7. `S7`: Tôi luôn tôn trọng sự đa dạng ý kiến, ứng xử văn minh và có trách nhiệm khi thảo luận, thể
   hiện quan điểm trên các hội nhóm/diễn đàn sinh viên trên mạng xã hội.
8. `S8`: Nhận thức đúng đắn về dân chủ giúp sinh viên chủ động bảo vệ quyền lợi hợp pháp của bản thân,
   đồng thời đấu tranh chống lại các biểu hiện tiêu cực, lệch chuẩn trong môi trường học đường.

## 5. Chữ mẫu không cần điền

`ID` trong câu "Mỗi placeholder *ID* trong báo cáo..." ở Phụ lục 2 là chữ mẫu, không phải chỗ cần điền.

## 6. Caveat

- Số liệu chỉ phản ánh mẫu tự chọn (phát trực tuyến, không phân tầng theo khóa/giới tính/chương trình);
  báo cáo đã nêu rõ điều này trong phần phương pháp ở Chương 2.
- Link khảo sát, ngày phát/khóa và `N` phải khớp với hồ sơ khảo sát của nhóm; không lấy số liệu từ
  nguồn thứ hai thay thế.
- Sau khi điền: `latexmk -xelatex -jobname=report report.tex`; kiểm tra số trang MỞ ĐẦU → KẾT LUẬN
  (giới hạn 30 trang, phần Phụ lục không tính), TOC, và số `Overfull` trong `report.log`.
