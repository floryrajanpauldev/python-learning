#using round(num, decimals)
def calculate_homework(homework_assignemnts_args):
    sum_of_grades = 0
    for homework in homework_assignemnts_args.values():
        sum_of_grades+=homework
    final_grade = round(sum_of_grades/len(homework_assignemnts_args), 2)
    print(final_grade)