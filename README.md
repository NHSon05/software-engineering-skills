# software-engineering-skills

Bộ skill UX/UI cho Claude Code và Codex, gồm 14 skill. 13 skill cùng 110 guide sắp xếp theo các chương của sách _Designing Interfaces_ (3rd ed.), nội dung viết độc lập, không trích từ sách. Skill còn lại, `ui-component-builder`, dùng để dựng giao diện bằng code.

Yêu cầu: macOS hoặc Linux, Python 3.10+, Git.

## Cách gọi

Mở phiên mới trong repo, rồi:

- **Gọi trực tiếp (nên dùng):** `/ui-forms-and-controls thiết kế form đăng ký khóa học`. Trong Codex, thay `/` bằng `$`.
- **Mô tả bình thường:** "Thiết kế bảng danh sách học sinh có lọc và phân trang". Agent tự chọn skill, nhưng không chắc lần nào cũng chọn đúng.

## Chọn skill

| Bạn đang cần                        | Skill                                |
| ----------------------------------- | ------------------------------------ |
| Hiểu mục tiêu, luồng của người dùng | `ux-user-behavior`                   |
| Chia trang, sitemap, cấu trúc admin | `ux-information-architecture`        |
| Menu, sidebar, breadcrumb           | `ux-navigation`                      |
| Bố cục màn hình, tab, panel         | `ui-layout`                          |
| Màu, chữ, khoảng cách               | `ui-visual-design`                   |
| Form, validation                    | `ui-forms-and-controls`              |
| Bảng, danh sách, tìm kiếm           | `ui-list-and-collection`             |
| Nút, undo, trạng thái chờ           | `ui-actions-and-feedback`            |
| Dashboard, biểu đồ                  | `ui-data-visualization`              |
| Giao diện di động                   | `ui-mobile`                          |
| Dựng trang, component; cài theme    | `ui-component-builder`               |
| Quản lý, mở rộng design system      | `ui-design-system`                   |
| Tự động hóa, gợi ý, giọng nói       | `ux-connected-and-assistive-systems` |
| Đánh giá giao diện có sẵn           | `ux-ui-audit`                        |

## Quy trình cho một tính năng mới

1. `ux-user-behavior`: chốt người dùng, mục tiêu và luồng chính.
2. `ux-information-architecture`: xác định các màn hình.
3. `ui-layout` cùng một skill chuyên biệt (form, bảng...): thiết kế và code.
4. `ux-ui-audit`: kiểm tra lại, kèm ảnh chụp hoặc đường dẫn code.

Việc nhỏ chỉ cần một skill ở bước 3.

## Dựng giao diện bằng component

`/ui-component-builder tạo trang đăng nhập gồm email, mật khẩu và nút đăng nhập`

Agent chia yêu cầu thành component, tìm trong dự án, rồi quyết định cho từng cái:

- **REUSE**: đã có và đủ dùng thì gọi lại.
- **EXTEND**: đã có nhưng thiếu khả năng thì sửa component, giữ nguyên hành vi ở những nơi đang gọi.
- **CREATE**: chưa có thì tạo trong `components/ui/`.

Dự án chưa có theme sẽ được cài [tokens.css](skills/ui-component-builder/assets/tokens.css) (Tailwind v4): font Open Sans, cỡ chữ lấy `base` = 16px = size `md` làm gốc, giao diện sáng/tối, màu `danger`, `warning`, `success`, `info`. Để đổi màu thương hiệu, thay 11 giá trị `--palette-brand-*`, rồi kiểm tra contrast:

```sh
python3 skills/ui-component-builder/scripts/check_tokens.py /duong-dan/tokens.css
```

## Viết yêu cầu

Nêu người dùng, mục tiêu, thiết bị, ràng buộc và đầu ra:

> `/ui-list-and-collection` Giáo viên cần tìm và chấm bài cho 200 học sinh, chủ yếu trên laptop. Dùng component Table có sẵn trong `src/components`. Đề xuất phương án trước, chưa code.

Nên thêm từ khóa tiếng Anh như `form validation`, `empty state`, vì bộ gợi ý pattern còn khớp tiếng Việt kém.

## Hook tự động

Khi một skill được gọi (trừ `ui-component-builder`), hook gợi ý vài pattern lúc đầu và yêu cầu agent review thêm một lượt trước khi kết thúc. Gợi ý dựa trên từ khóa nên có thể không liên quan. Chi tiết: [hooks/native-review.md](hooks/native-review.md).

## Cài vào dự án khác

Không copy riêng từng thư mục skill, vì symlink sẽ hỏng. Chạy từ repo này, xem trước rồi mới cài:

```sh
python3 generate-ux-ui-skills.py --target /duong-dan/du-an --dry-run
python3 generate-ux-ui-skills.py --target /duong-dan/du-an
```

Lệnh này cũng thêm hook vào `.claude/settings.json` và `.codex/hooks.json` của dự án đích. Hãy xem lại hai file này, rồi mở phiên mới.

## Chỉnh sửa và kiểm tra

`skills/`, `references/`, `hooks/`, `scripts/` và `tests/test_native_review.py` do `generate-ux-ui-skills.py` sinh ra. Hãy sửa nội dung trong generator: nếu sửa thẳng các file này, generator sẽ báo xung đột và không ghi gì. Riêng `skills/ui-component-builder/` được viết tay, hãy sửa trực tiếp.

```sh
python3 -m unittest discover -s tests
```

## Giới hạn hiện tại

- Ngoài `ui-component-builder`, các skill chưa có ngưỡng accessibility hay design token cụ thể. Hãy ghi thẳng trong yêu cầu, ví dụ "đạt WCAG 2.2 AA".
- Ví dụ trong các guide chỉ xoay quanh phần mềm giáo dục.
- Chưa có eval đo hiệu quả của bộ skill.
