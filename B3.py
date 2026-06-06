"""
(1) Phân tích và thiết kế giải pháp

1. Phân tích Input/Output các hàm

- input_teams()
  + Input: Chuỗi tên các đội tuyển cách nhau bởi dấu phẩy.
  + Output: Không trả về giá trị.
  + Chức năng:
      * Dùng split(',') để tách danh sách đội.
      * Dùng List Comprehension kết hợp strip() và upper()
        để chuẩn hóa dữ liệu.
      * Loại bỏ các đội trùng lặp trước khi lưu.

- create_match_schedule(team_list)
  + Input: List chứa các đội tuyển.
  + Output:
      * List chứa các trận đấu.
  + Chức năng:
      * Dùng itertools.combinations().
      * Sinh tất cả các cặp đấu không trùng lặp.
      * Trả về danh sách dạng:
        "TEAM A vs TEAM B".

- display_match_schedule()
  + Input: Không có.
  + Output: Không trả về giá trị.
  + Chức năng:
      * Kiểm tra điều kiện dữ liệu.
      * Gọi hàm tạo lịch thi đấu.
      * Hiển thị kết quả.

- generate_match_ids(schedule_list)
  + Input:
      * List các trận đấu.
  + Output:
      * List chứa Match ID.
  + Chức năng:
      * Tách tên đội bằng split(" vs ").
      * Lấy 3 ký tự đầu tiên.
      * Nếu ngắn hơn 3 ký tự:
        dùng F-String padding {:X<3}.
      * Ghép thành Match ID.

- display_match_ids()
  + Input: Không có.
  + Output: Không trả về giá trị.
  + Chức năng:
      * Hiển thị danh sách Match ID.

2. Đề xuất giải pháp

- teams_list lưu danh sách đội tuyển.
- match_schedule lưu danh sách trận đấu.

- Sự khác biệt giữa combinations và permutations:

  + combinations (Tổ hợp):
      (A, B)
      (A, C)
      (B, C)

    Không phân biệt thứ tự.

    A gặp B và B gặp A được xem là
    cùng một trận đấu.

  + permutations (Chỉnh hợp):
      (A, B)
      (B, A)
      (A, C)
      (C, A)

    Có phân biệt thứ tự.

    A gặp B và B gặp A được xem là
    hai kết quả khác nhau.

- Bài toán vòng tròn một lượt yêu cầu:

    Mỗi đội gặp nhau đúng 1 lần.

  Vì vậy phải dùng combinations().

  Nếu dùng permutations() sẽ sinh
  các trận trùng lặp.

- Luồng tạo Match ID:

    Trận số 1
    => M01

    Trận số 2
    => M02

    Trận số 10
    => M10

  Sử dụng F-String:

      f"{match_number:02d}"

  Ý nghĩa:
      0  -> thêm số 0 phía trước
      2  -> tổng độ dài 2 ký tự
      d  -> số nguyên

  Ví dụ:

      1  -> 01
      5  -> 05
      12 -> 12

- Padding tên đội:

      f"{team[:3]:X<3}"

  Ví dụ:

      T1  -> T1X
      DK  -> DKX
      WBG -> WBG
"""

import itertools

teams_list = []
match_schedule = []


def input_teams():
    """Nhập và chuẩn hóa danh sách đội tuyển."""
    global teams_list

    print("--- NHẬP DANH SÁCH ---")

    team_input = input(
        "Nhập các đội (cách nhau bởi dấu phẩy): "
    )

    teams = [
        team.strip().upper()
        for team in team_input.split(",")
        if team.strip()
    ]

    unique_teams = []

    for team in teams:
        if team not in unique_teams:
            unique_teams.append(team)

    teams_list = unique_teams

    print(
        f"Đã ghi nhận {len(teams_list)} đội: "
        f"{teams_list}"
    )


def create_match_schedule(team_list):
    """Tạo danh sách trận đấu bằng combinations."""
    matches = itertools.combinations(
        team_list,
        2
    )

    return [
        f"{team_a} vs {team_b}"
        for team_a, team_b in matches
    ]


def display_match_schedule():
    """Hiển thị lịch thi đấu vòng bảng."""
    global match_schedule

    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    if len(teams_list) < 2:
        print(
            "Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu."
        )
        return

    match_schedule = create_match_schedule(
        teams_list
    )

    for index, match in enumerate(
        match_schedule,
        start=1
    ):
        print(f"{index}. {match}")

    print(
        f"Tổng số trận đấu: "
        f"{len(match_schedule)} trận."
    )


def generate_match_ids(schedule_list):
    """Sinh Match ID cho từng trận đấu."""
    match_ids = []

    for index, match in enumerate(
        schedule_list,
        start=1
    ):
        team_a, team_b = match.split(" vs ")

        team_a_code = f"{team_a[:3]:X<3}"
        team_b_code = f"{team_b[:3]:X<3}"

        match_id = (
            f"M{index:02d}-"
            f"{team_a_code}-"
            f"{team_b_code}"
        )

        match_ids.append(
            (
                match,
                match_id
            )
        )

    return match_ids


def display_match_ids():
    """Hiển thị Match ID."""
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    if len(match_schedule) == 0:
        print(
            "Vui lòng tạo lịch thi đấu trước khi sinh mã ID."
        )
        return

    match_ids = generate_match_ids(
        match_schedule
    )

    for index, (match, match_id) in enumerate(
        match_ids,
        start=1
    ):
        print(
            f"Trận {index} "
            f"({match}) "
            f"-> ID: {match_id}"
        )


while True:
    print("""
============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================
""")

    choice = input(
        "Chọn chức năng (1-4): "
    ).strip()

    match choice:
        case "1":
            input_teams()

        case "2":
            display_match_schedule()

        case "3":
            display_match_ids()

        case "4":
            print(
                "Hệ thống bốc thăm giải đấu đã đóng."
            )
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4!"
            )