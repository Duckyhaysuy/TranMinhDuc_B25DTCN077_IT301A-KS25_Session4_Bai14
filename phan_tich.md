1. Input / Output

Đầu vào của cả ba hàm là ba số nguyên seed, counter, mod.

Trường hợp	otp_value_v1, otp_value_v2 (trả về int)	otp_message (trả về str)
Thường (7, 3, 1000000)	343	Mã xác thực lần 3: 000343
Bẫy 1: counter = 0, mod > 1	1	mã 000001
Bẫy 2: mod = 1	0	mã 000000
Bẫy 3: seed > mod	vẫn đúng nhờ lấy dư	mã đúng
Bẫy 4: counter < 0	không áp dụng (hàm yêu cầu counter >= 0)	Bộ đếm không hợp lệ.
Bẫy 4: mod < 1 hoặc > 1000000	không áp dụng	Cấu hình thiết bị không hợp lệ.
Bẫy 5: counter = 5000 hoặc 10^9	có kết quả ngay	có mã

Nếu cả counter và mod đều sai, hàm báo lỗi bộ đếm trước (đề không quy định thứ tự).

2. Các giải pháp
Cách của bạn trong nhóm (chỉ để so sánh): đệ quy giảm 1
slow(c): nếu c == 0 trả về 1 % mod
         trả về (seed * slow(c - 1)) % mod

Cần c + 1 lời gọi lồng nhau. Python giới hạn khoảng 1000 tầng nên counter lớn bị RecursionError.

Giải pháp 1: đệ quy chia đôi

Muốn tính 7^c thì tính 7^(c//2) một lần rồi bình phương. Nếu c lẻ thì nhân thêm 7. Ví dụ: 7^3 = (7^1)^2 * 7 = 49 * 7 = 343.

v1(c): nếu c == 0 trả về 1 % mod
       half = v1(c // 2)
       result = (half * half) % mod
       nếu c lẻ: result = (result * (seed % mod)) % mod
       trả về result

Ba câu hỏi kiểm tra đệ quy:

Điều kiện dừng là gì? counter == 0.
Mỗi lần gọi có tiến gần điều kiện dừng không? Có, counter giảm còn một nửa.
Kết quả lời gọi con được dùng thế nào? Bình phương, nhân thêm seed nếu counter lẻ.

Độ sâu call stack lớn nhất: số bit của counter + 1 (31 tầng khi counter = 10^9).

Giải pháp 2: vòng lặp bình phương liên tiếp

Viết counter dưới dạng nhị phân. base lần lượt là seed^1, seed^2, seed^4...; gặp bit 1 thì nhân base vào kết quả. Ví dụ: 3 = 2 + 1 nên 7^3 = 7^1 * 7^2 = 7 * 49 = 343.

result = 1 % mod; base = seed % mod
khi counter > 0:
    nếu counter lẻ: result = (result * base) % mod
    base = (base * base) % mod
    counter = counter // 2
trả về result
3. Đo thời gian

Python 3.13.18, Linux x86_64, Intel Xeon 2.30GHz (máy ảo, 2 CPU). timeit với number=10000, repeat=5, lấy lần nhanh nhất; seed = 7, mod = 1000000. Đơn vị: micro giây cho một lần gọi.

counter	Đệ quy giảm 1	v1	v2	Lời gọi (giảm 1)	Lời gọi (v1)
100	4.75	0.67	0.56	101	8
200	9.47	0.75	0.64	201	9
400	29.97	0.83	0.71	401	10
800	68.56	0.92	0.78	801	11
10^6	không đo (RecursionError)	1.89	1.72		21
10^9	không đo (RecursionError)	2.86	2.46		31

Số lời gọi của v1 được đếm bằng biến calls (thêm vào một bản sao của v1). Số lời gọi của đệ quy giảm 1 là c + 1.

4. So sánh
Tiêu chí	Đệ quy giảm 1	v1: đệ quy chia đôi	v2: vòng lặp
Thời gian	O(c)	O(log c)	O(log c)
Bộ nhớ phụ	O(c)	O(log c)	O(1)
Đo ở c = 800	68.56 µs	0.92 µs	0.78 µs
Dễ đọc, bảo trì	Dễ nhất	Dễ hiểu	Cần hiểu nhị phân
Phù hợp thiết bị	Không, lỗi khi c khoảng 1000	Tốt	Tốt nhất

(c là counter. Big-O coi mỗi phép nhân tốn thời gian hằng số vì số luôn nhỏ.)

5. Lựa chọn

Chọn v2 cho otp_message: thời gian O(log c) như v1 nhưng bộ nhớ chỉ O(1), không dùng call stack, và đo được nhanh hơn một chút. Điều này hợp với thiết bị có bộ xử lý yếu. Đổi lại, v2 khó hiểu hơn v1 một chút.

6. Chạy tay: seed = 3, counter = 13, mod = 1000
v1
Lời gọi (counter)	half	Tính	Trả về	Số phép nhân
13 → gọi 6			(chờ)	
6 → gọi 3			(chờ)	
3 → gọi 1			(chờ)	
1 → gọi 0			(chờ)	
0		điều kiện dừng	1	0
quay lên 1	1	11 = 1, lẻ: 13	3	2
quay lên 3	3	33 = 9, lẻ: 93	27	2
quay lên 6	27	27*27 = 729	729	1
quay lên 13	729	729729 % 1000 = 441, lẻ: 4413 % 1000	323	2

Tổng: 7 phép nhân.

v2 (bắt đầu: result = 1, base = 3)
Vòng	counter	result sau vòng	base sau vòng	Số phép nhân
1	13 (lẻ)	3	9	2
2	6 (chẵn)	3	81	1
3	3 (lẻ)	243	561	2
4	1 (lẻ)	323	721	2

Kết quả 323, tổng 7 phép nhân. Đệ quy giảm 1 cần 13 phép nhân.