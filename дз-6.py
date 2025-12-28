result = []

def divider(a, b):
    if a < b:
        raise ValueError("a меньше b")
    if b > 100:
        raise IndexError("b больше 100")
    return a / b


data = {10: 2, 2: 5, "123": 4, 18: 0, 8: 4, 200: 150}

for key in data:
    try:
        print(f"Пробуем делить {key} на {data[key]}")
        res = divider(key, data[key])
        result.append(res)
    except Exception as e:
        print(f"Поймано исключение: {type(e).name} — {e}")