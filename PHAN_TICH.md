# Phân tích và thiết kế: kỳ dòng tiền thấp nhất Techcombank

## 1. Input / Output
| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Bẫy / thông báo |
|---|---|---|---|
| 1. Xem dòng tiền | Không nhập | Chuỗi các dòng tiền theo ngày, cuối `Có n ngày` | Danh mục luôn gồm 15 số của mẫu |
| 2. Chọn giải pháp | `"1"` hoặc `"2"`, cho phép khoảng trắng | `Đang dùng giải pháp 1/2` | Sai: `Giải pháp phải là 1 hoặc 2` |
| 3. Tìm một kỳ | Số ngày nguyên từ 1 đến n | `Kỳ k ngày: ngày s đến e, dòng tiền ròng ±t triệu` | Ngoài phạm vi: `Số ngày phải là số nguyên từ 1 đến n` |
| 4. Nhiều kỳ | Chuỗi `"3; 5; 7"` | Một dòng `Kỳ...` cho mỗi độ dài theo thứ tự nhập | Rỗng: `Chưa nhập số ngày nào`; phần thứ m sai: `Số thứ m: <lỗi>` |
| 5. Đo | Không nhập | Ba dòng n=2000, 4000, 8000 và thời gian hai giải pháp | Không có lỗi |
| 6. Thoát | Không nhập | `Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Tạo list dòng tiền.
2. Chọn giải pháp 2 làm mặc định.
3. In menu và đọc lựa chọn.
4. Chức năng 2 đổi hàm tìm.
5. Chức năng 3 kiểm tra k rồi gọi hàm đang chọn.
6. Chức năng 4 tách chuỗi bằng `;`, kiểm tra từng phần bằng vị trí 1-based và gọi hàm.
7. Chức năng 5 chạy `benchmark`.
8. Chức năng 6 thoát.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Giải pháp 1 thử từng kỳ bắt đầu `s` và cộng `k` phần tử, giữ tổng nhỏ nhất; khi bằng nhau không thay đổi kỷ lục.

```text
Nếu k không hợp lệ: trả None
best_start = 1
best_total = tổng(flows[0:k])
for start từ 2 đến n-k+1:
    total = tổng(flows[start-1:start-1+k])
    if total < best_total:
        best_start = start
        best_total = total
trả (best_start, best_total)
```

Giải pháp 2 tính trước kỳ đầu. Sau đó dùng cửa sổ trượt: bỏ phần tử ra khỏi bên trái và thêm phần tử ở bên phải. Với ngày bắt đầu từ 1, khi vị trí `right` (0-based) vừa thêm vào:

```text
start = right - k + 2
```

vì sau phép thay đổi, ngày đầu của cửa sổ là `right-k+1` ở chỉ số 0-based.

## 4. Chạy tay giải pháp 2 với kỳ 3 ngày

Dữ liệu mẫu: `[12,-5,-8,20,-3,-15,-9,-17,30,-2,-6,-11,-4,25,-20]`.

| Kỳ | Ngày thêm vào | Ngày bỏ ra | Tổng | Kỷ lục |
|---|---:|---:|---:|---|
| 1-3 | 12, -5, -8 | — | -1 | ngày 1: -1 |
| 2-4 | 20 | 12 | 7 | ngày 1: -1 |
| 3-5 | -3 | -5 | 9 | ngày 1: -1 |
| 4-6 | -15 | -8 | -26 | ngày 4: -26 |
| 5-7 | -9 | 20 | -27 | ngày 5: -27 |
| 6-8 | -17 | -3 | -41 | ngày 6: -41 |

## 5. Số âm và cửa sổ trượt

Cửa sổ trượt vẫn đúng với số âm vì công thức cập nhật chỉ cộng giá trị thêm và trừ giá trị bỏ ra; không dùng dấu để loại trừ dữ liệu. Kỷ lục ban đầu phải là tổng cửa sổ đầu tiên, không phải 0, vì một list toàn dương có mọi tổng dương và 0 sẽ sai. Với tổng bằng nhau, chỉ thay kỷ lục khi tổng nhỏ hơn để giữ kỳ sớm nhất.

## 6. So sánh 5 tiêu chí và số đo
| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm: cộng lại k ngày cho n-k+1 kỳ | Nhanh: tính một lần rồi cập nhật O(1) |
| Bộ nhớ | O(1) ngoài list đầu vào | O(1) |
| Dễ đọc | Trực tiếp nhưng lặp lồng/ cộng lát cắt | Rõ ràng, công thức cửa sổ ngắn |
| Dễ bảo trì | Dễ hiểu, có nhiều phép cộng | Cần chú ý chỉ số `right-k+2` |
| Phù hợp bối cảnh | Tập nhỏ hoặc khi cần phiên bản tham chiếu | 300.000 ngày và chuyển đổi theo thời gian |

`benchmark` trên máy chạy Python 3.13.18 đã cho hai giải pháp cùng kết quả và giải pháp 2 vượt trội khi n tăng.

## 7. Lựa chọn

Chọn giải pháp 2 làm mặc định. Với k cố định, tổng ban đầu chỉ tính một lần và mỗi kỳ sau cập nhật trong O(1). Phần còn lại là một vòng duyệt n-k phần tử, nên tổng thời gian O(n) thay vì O(nk).
