"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


def _comes_before(a, b):
    """Trả về True nếu cặp (điểm, mã) a đứng trước b.
    Điểm cao đứng trước; cùng điểm thì mã nhỏ hơn đứng trước.
    """
    if a[0] != b[0]:
        return a[0] > b[0]
    return a[1] < b[1]


class SellerRanking:
    def __init__(self):
        # _board lưu list các cặp (rating, code) luôn đã xếp theo thứ tự giảm dần của rating, tăng dần của code.
        # _ratings ánh xạ code -> rating để kiểm tra tồn tại / trùng lặp trong O(1).
        self._board = []
        self._ratings = {}

    def _insert_item(self, item):
        """Chèn item = (rating, code) vào _board đang xếp sẵn bằng một lượt Insertion sort: O(n)."""
        self._board.append(item)
        j = len(self._board) - 2
        while j >= 0 and _comes_before(item, self._board[j]):
            self._board[j + 1] = self._board[j]
            j -= 1
        self._board[j + 1] = item

    def _find_index(self, code):
        """Tìm vị trí của code trong _board: O(n)."""
        for i, (_, c) in enumerate(self._board):
            if c == code:
                return i
        return -1

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        norm_code = normalize(code)
        if not is_valid_code(norm_code):
            return f"Mã không hợp lệ: {norm_code}"
        if not (0 <= rating <= 5):
            return f"Điểm không hợp lệ: {rating}"
        if norm_code in self._ratings:  # O(1) nhờ dict
            return f"Shop đã có: {norm_code}"

        self._ratings[norm_code] = rating
        self._insert_item((rating, norm_code))  # O(n)
        return f"Đã thêm {norm_code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        norm_code = normalize(code)
        if not (0 <= rating <= 5):
            return f"Điểm không hợp lệ: {rating}"
        if norm_code not in self._ratings:  # O(1)
            return f"Không có shop {norm_code}"

        old_rating = self._ratings[norm_code]
        self._ratings[norm_code] = rating

        # Bỏ shop cũ khỏi _board trước khi chèn lại để không bị trùng và giữ đúng thứ tự: O(n).
        idx = self._find_index(norm_code)
        if idx != -1:
            self._board.pop(idx)
        self._insert_item((rating, norm_code))  # O(n)
        return f"Đã cập nhật {norm_code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0:
            return []
        limit = min(k, len(self._board))
        return [
            f"{i + 1}. {self._board[i][1]} {self._board[i][0]} sao"
            for i in range(limit)
        ]

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        norm_code = normalize(code)
        if norm_code not in self._ratings:  # O(1)
            return f"Không có shop {norm_code}"
        idx = self._find_index(norm_code)  # O(n)
        return f"{norm_code} đứng thứ {idx + 1}/{len(self._board)}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))