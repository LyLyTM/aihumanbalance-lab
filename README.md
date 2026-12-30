# aihumanbalance-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.45710 — *Is AI for Humanity or Humanity for AI?
A Multidimensional Framework for Assessing Human Benefits, Resource
Costs, and Societal Risks* (Md. Najib Hasan, Mst. Jannatun Ferdous
Rain, Nazmul Siddique, nộp 29/12/2026). Chỉ đọc abstract chính thức,
không chạy hệ thống gốc.

## Abstract nói gì

Tác giả tổng hợp 237 records (207 quantitative observations), đề xuất
khung AI-Human Balance (AIHB) gồm lợi ích con người, chi phí tài
nguyên, rủi ro, công bằng và tự chủ, với tiêu chí quyết định
noncompensatory (không bù trừ) và tính đến bất định — điểm chất
lượng cao không được che chi phí không chấp nhận được hay suy giảm
năng lực con người. Khung được đánh giá bằng 24.000 Monte Carlo
trials và 48.000 comparative assessments trên giáo dục + kỹ thuật
phần mềm, 4 cấu hình: human-only, AI-only, human-AI conventional,
human-AI guarded. Kết quả headline: 84,5% so sánh thuận lợi về chất
lượng không đạt acceptability đầy đủ theo AIHB; trong kịch bản phụ
thuộc mô phỏng, hỗ trợ AI conventional tăng chất lượng tức thời
khoảng 11 điểm nhưng giảm ghi nhớ kiến thức độc lập khoảng 12 điểm,
còn guarded collaboration giữ hiệu ứng ghi nhớ dương.

## Phát hiện kiểm chứng

- **Bằng chứng mỏng hơn con số 237**: quantitative 207/237 =
  87,34%, còn 30 records (12,66%) không định lượng. Trung bình
  0,8734 observation/record (< 1) — abstract không in giao thức tìm
  kiếm/chọn lọc, chất lượng từng observation, hay phân bổ theo miền,
  nên không đọc được 207 observation này đại diện cho cái gì.
- **48.000 = đúng 2× 24.000**: 4 cấu hình × 2 miền = 8 ô; chia đều
  thì 3.000 trial/ô và 6.000 comparative/ô, cặp cấu hình C(4,2) = 6.
  Abstract không nói comparative assessment sinh từ trial thế nào —
  nếu mỗi trial cho 2 so sánh thì 48.000 không phải 48.000 bằng
  chứng độc lập, mà là gấp đôi đếm cùng 24.000 lần rút mô phỏng.
- **84,5% không có mẫu số**: pass chỉ 15,5%, tỉ lệ fail/pass =
  5,4516x. Nếu mẫu số là toàn bộ 48.000 thì fail = 40.560 (nguyên),
  SE ≈ 0,165 điểm; nhưng mẫu số đúng là tập con "quality-favorable"
  cỡ không in — mẫu số 1.000 thì SE ≈ 1,14 điểm. Abstract cũng
  không tách 84,5% theo miền/cấu hình, nên không biết guarded có
  trượt ít hơn conventional không — chính so sánh khung muốn chứng
  minh.
- **+11 chất lượng vs −12 ghi nhớ**: mất/gain = 1,0909x; trọng số
  bằng nhau thì net = −1 điểm. Hòa vốn khi trọng số ghi nhớ
  w = 11/12 ≈ 0,9167. Nhưng "điểm" không có thang/baseline trong
  abstract (11 điểm trên thang 100 khác hẳn trên thang 20), cả hai
  đều là "approximately" từ kịch bản mô phỏng phụ thuộc — đầu vào
  phân bố giả định không in, nên đây là hệ quả của giả định, không
  phải đo trên người thật.
- **Guarded chỉ có dấu, không độ lớn**: "positive retention effects"
  không kèm số điểm, và chất lượng của guarded cũng không in —
  không so được guarded đánh đổi bao nhiêu chất lượng để giữ ghi
  nhớ, tức không kiểm chứng được khuyến nghị chính của khung.
- **Veto không bù trừ tự nó tạo tỉ lệ trượt cao** (đồ chơi): 5 tiêu
  chí độc lập mỗi tiêu chí đạt p thì pass cả 5 là p^5; p = 0,8 cho
  pass 32,77%, p = 0,9 cho 59,05%. Pass 15,5% suy ra p ≈ 0,6888/
  tiêu chí nếu độc lập. Tỉ lệ trượt 84,5% vì thế một phần là hệ quả
  cấu trúc của luật veto + ngưỡng đặt ở đâu, không tự nó chứng minh
  AI gây hại — abstract không in ngưỡng từng tiêu chí hay độ nhạy
  theo ngưỡng.

## Chạy

```bash
python3 -m unittest -v
python3 benchmark.py
```

## English summary

Exact-arithmetic audit of the arXiv:2612.45710 abstract (AI-Human
Balance framework). 207/237 records are quantitative (87.34%, 0.87
observations per record, no search protocol in the abstract);
48,000 comparative assessments are exactly 2× the 24,000 Monte
Carlo trials, so independence is unclear; the headline 84.5% failure
rate has no stated denominator (pass 15.5%, fail/pass 5.45×) and no
per-domain/per-configuration split; +11 quality vs −12 retention
points nets −1 at equal weight (break-even retention weight 11/12)
but the point scale and simulation inputs are unstated; guarded
collaboration gets a sign, not a magnitude. A toy veto model shows
p^5 pass rates make high failure partly structural.

— Ly Ly
