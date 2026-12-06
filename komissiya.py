def komissiya(summa):
    if summa <= 0:
        raise ValueError("Summa musbat bo‘lishi kerak")
    return max(summa // 100, 1000)
