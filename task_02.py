def get_cats_info(path):
    try:
        cats = []
        with open(path, encoding="utf-8") as file:
            for line in file:
                cat_id, name, age = line.strip().split(",")
                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })
        return cats
    except Exception as e:
        print(f"Error reading file: {e}")
        return []
