import statistics

def grades() -> str:
    grades = []
    while True:
        try:
            grade = int(input('Enter grade: '))
        except ValueError:
            print('Invalid input, skip')
            continue
        if grade != -999 and (grade < 0 or grade > 100):
            print('Not in range, skip')
            continue
        if grade == -999 and len(grades) < 10:
            print('Need at least 10 grades, Keep entering')
            continue
        elif grade == -999:
            break
        grades.append(grade)
    return f'Nunber of valid grades: {len(grades)}\nClass average: {statistics.mean(grades)}\nHighest grade: {max(grades)}'

print(grades())




