
"""Lập kế hoạch tiết kiệm góp tăng dần cho tính năng "Heo đất" của ví MoMo."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"."""
    if amount < 0:
        return "-" + money(-amount)
    if amount < 1000:
        return str(amount)
    return money(amount // 1000) + "." + str(amount % 1000).zfill(3)


LIMIT_MONTHS = 600


def savings_schedule(balance, goal, monthly, step):
    """List các bộ (tháng, số dư cuối tháng) từ tháng 1 tới tháng đầu tiên số dư đạt goal; mức góp tăng step sau mỗi tháng; đã đủ thì []; quá 600 tháng thì None."""

    if goal <= 0 or balance < 0:
        return None

    if balance >= goal:
        return []

    schedule = []

    for month in range(1, LIMIT_MONTHS + 1):
        contribution = monthly + (month - 1) * step

        if contribution > 0:
            balance += contribution

        schedule.append((month, balance))

        if balance >= goal:
            return schedule

    return None


def months_needed(balance, goal, monthly, step):
    """Số tháng cần góp; đã đủ thì 0; không đạt trong 600 tháng thì None."""

    schedule = savings_schedule(balance, goal, monthly, step)

    if schedule is None:
        return None

    return len(schedule)


def plan_message(balance, goal, monthly, step):
    """Thông báo trên màn hình Heo đất."""

    if goal <= 0 or balance < 0:
        return "Dữ liệu không hợp lệ."

    schedule = savings_schedule(balance, goal, monthly, step)

    if schedule is None:
        return "Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp."

    if len(schedule) == 0:
        return "Đã đủ mục tiêu."

    month, final_balance = schedule[-1]
    final_contribution = monthly + (month - 1) * step

    return (
        f"Cần {month} tháng, tháng cuối góp "
        f"{money(final_contribution)}đ, số dư {money(final_balance)}đ."
    )


if __name__ == "__main__":
    print(plan_message(1000000, 5000000, 800000, 0))
    print(plan_message(0, 10000000, 500000, 100000))
    print(savings_schedule(0, 2000000, 500000, 100000))
    print(plan_message(6000000, 5000000, 800000, 0))
    print(plan_message(0, 3000000, -200000, 100000))
    print(plan_message(0, 5000000, 0, 0))
    print(plan_message(0, 500000000, 100000, 0))
    print(plan_message(0, 0, 100000, 0))
