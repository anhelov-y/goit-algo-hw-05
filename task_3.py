import timeit
import os


# -------------------Алгоритм Кнута–Морріса–Пратта (KMP)-----------------------
def kmp_search(text, pattern):
    if not pattern:
        return 0

    lps = [0] * len(pattern)
    j = 0

    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j

    j = 0
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == len(pattern):
            return i - j + 1

    return -1


# -------------------Алгоритм Боєра–Мура-----------------------
def bm_search(text, pattern):
    m = len(pattern)
    n = len(text)

    if m == 0:
        return 0

    shift = {pattern[i]: m - i - 1 for i in range(m - 1)}

    i = m - 1
    while i < n:
        j = m - 1
        k = i
        while j >= 0 and text[k] == pattern[j]:
            j -= 1
            k -= 1
        if j < 0:
            return k + 1

        i += shift.get(text[i], m)

    return -1


# -------------------Алгоритм Рабіна–Карпа-----------------------
def rabin_karp(text, pattern):
    m = len(pattern)
    n = len(text)

    if m > n:
        return -1

    p_hash = sum(ord(c) for c in pattern)
    t_hash = sum(ord(c) for c in text[:m])

    for i in range(n - m + 1):
        if p_hash == t_hash and text[i:i+m] == pattern:
            return i

        if i < n - m:
            t_hash = t_hash - ord(text[i]) + ord(text[i + m])

    return -1


# -------------------АВТОСТВОРЕННЯ ФАЙЛІВ-----------------------

def create_file_if_missing(filename, content):
    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Файл створено автоматично: {filename}")
    else:
        print(f"Файл знайдено: {filename}")


text1_content = """Це тестовий текст для перевірки роботи алгоритмів пошуку.
Алгоритм КМП, алгоритм Боєра-Мура та алгоритм Рабіна-Карпа повинні знайти слово 'алгоритм'.
"""

text2_content = """Другий текст містить трохи іншу структуру. Тут також зустрічається слово алгоритм,
але в інших місцях та у меншій кількості.
"""

create_file_if_missing("article1.txt", text1_content)
create_file_if_missing("article2.txt", text2_content)


# -------------------Читання текстів-----------------------
with open("article1.txt", "r", encoding="utf-8") as f:
    text1 = f.read()

with open("article2.txt", "r", encoding="utf-8") as f:
    text2 = f.read()

pattern_ok = "алгоритм"
pattern_fake = "fj39fj39fj39fj39"


# -------------------Вимірювання часу-----------------------
print("\n--- Пошук у TEXT1 ---")
print("KMP:", timeit.timeit(lambda: kmp_search(text1, pattern_ok), number=10))
print("BM:", timeit.timeit(lambda: bm_search(text1, pattern_ok), number=10))
print("RK:", timeit.timeit(lambda: rabin_karp(text1, pattern_ok), number=10))

print("\n--- Пошук у TEXT2 ---")
print("KMP:", timeit.timeit(lambda: kmp_search(text2, pattern_ok), number=10))
print("BM:", timeit.timeit(lambda: bm_search(text2, pattern_ok), number=10))
print("RK:", timeit.timeit(lambda: rabin_karp(text2, pattern_ok), number=10))
