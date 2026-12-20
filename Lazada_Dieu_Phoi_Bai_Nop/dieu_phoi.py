LABELS = ('Hỏa tốc', 'Nhanh', 'Tiêu chuẩn')
RANKS = {label.casefold(): i for i, label in enumerate(LABELS)}


def priority_rank(label):
    return RANKS.get(label.strip().casefold(), -1)


def time_to_minutes(text):
    if len(text) != 5 or text[2] != ':' or any(c not in '0123456789' for c in text[:2] + text[3:]):
        return -1
    hour, minute = int(text[:2]), int(text[3:])
    return hour * 60 + minute if hour < 24 and minute < 60 else -1


def dispatch_order(orders):
    if not orders:
        return ['Không có đơn']
    valid, errors = [], []
    for code, label, clock in orders:
        rank = priority_rank(label)
        if rank == -1:
            errors.append(f"Bỏ qua {code}: mức ưu tiên '{label}' không hợp lệ")
            continue
        minutes = time_to_minutes(clock)
        if minutes == -1:
            errors.append(f"Bỏ qua {code}: giờ '{clock}' không hợp lệ")
            continue
        valid.append(((rank, minutes, code), f'{code} | {LABELS[rank]} | {clock}'))
    # Insertion sort: chỉ dịch các phần tử lớn hơn khóa, O(m + I).
    for i in range(1, len(valid)):
        current = valid[i]
        j = i - 1
        while j >= 0 and valid[j][0] > current[0]:
            valid[j + 1] = valid[j]
            j -= 1
        valid[j + 1] = current
    return [line for _, line in valid] + errors


if __name__ == '__main__':
    orders = [('LZ1001', 'Tiêu chuẩn', '08:05'), ('LZ1002', 'Nhanh', '08:20'),
              ('LZ1003', 'Hỏa tốc', '08:40'), ('LZ1004', 'NHANH', '07:55'),
              ('LZ1005', 'Siêu tốc', '08:00'), ('LZ1006', ' hỏa tốc ', '08:40'),
              ('LZ1007', 'Nhanh', '25:10'), ('LZ0999', 'Hỏa tốc', '08:40')]
    for line in dispatch_order(orders):
        print(line)
    print(dispatch_order([]))
