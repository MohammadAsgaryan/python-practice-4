n = int(input())
females = []
males = []

for _ in range(n):
    line = input().strip()
    gender, raw_name, language = line.split('.')
    name = raw_name.lower().capitalize()

    if gender == 'f':
        females.append((name, language))
    else:
        males.append((name, language))

# مرتب‌سازی بر اساس نام
females.sort(key=lambda x: x[0])
males.sort(key=lambda x: x[0])

# چاپ خروجی
for name, lang in females:
    print(f"f {name} {lang}")
for name, lang in males:
    print(f"m {name} {lang}")
