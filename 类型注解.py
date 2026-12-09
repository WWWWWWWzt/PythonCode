# 类型注解
list_srt1: list[str] = []
list_srt1.append("awasd")
# list_srt1.append(123) （报错）
a = 1203


def calc(scores: list[int]) -> float:
    return sum(scores) / len(scores)
