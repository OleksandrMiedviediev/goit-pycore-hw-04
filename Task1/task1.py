from pathlib import Path

path = Path('developers_salary.txt')

def total_salary(path):
    total_salary_amount = 0
    developer_count = 0
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip().split(",")
                salary = int(line[1])
                total_salary_amount += salary
                developer_count += 1
        if developer_count == 0:
            average_salary = 0
        else:
            average_salary = total_salary_amount // developer_count
        return total_salary_amount, average_salary
    except FileNotFoundError:
        print("Файл не знайдено")
        return 0, 0
    except Exception as err:
        print(f"Possible file format error: {err}")
        return 0, 0
total, average = total_salary(path)
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")