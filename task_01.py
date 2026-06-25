def total_salary(path):
    with open(path, "r", encoding="utf-8") as file:
        total = 0
        salary_sum = 0
        for line in file:
            total+=1
            arr = line.split(",")
            salary_sum += float(arr[1].strip())
        average_salary = salary_sum / total if total else 0
        return (salary_sum, average_salary)