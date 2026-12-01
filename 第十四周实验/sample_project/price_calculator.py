# 教学说明：本文件用于带有一个故意保留的折扣计算错误，供第十四周智能体修复。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""带有一个故意保留的折扣计算错误，供第十四周智能体修复。"""


def discounted_total(unit_price: float, quantity: int, discount: float) -> float:
    """返回折扣后的总价；discount 应位于 0 到 1 之间。"""
    if unit_price < 0 or quantity < 0:
        raise ValueError("价格和数量不能为负数")
    if not 0 <= discount <= 1:
        raise ValueError("折扣比例必须位于 0 到 1 之间")
    return round(unit_price * quantity * (1 - discount), 2)

