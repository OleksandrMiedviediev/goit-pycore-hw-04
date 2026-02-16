def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    cat_id, name, age = line.split(",")
                    cat_info = {
                        "id": cat_id,
                        "name": name,
                        "age": age
                    }
                    cats.append(cat_info)
                except ValueError:
                    print(f"Некоректний формат рядка: {line}")
    except FileNotFoundError:
        print("Файл не знайдено.")
    except Exception as e:
        print(f"Сталася помилка при читанні файлу: {e}")
    return cats


cats_info = get_cats_info("cats_file.txt")
print(cats_info)
