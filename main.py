def count_of_failures(attempts):
    fail_count = 0

    for attempt in attempts:
        if attempt == "FAIL":
            fail_count += 1

    print("How many failed attempst?:", fail_count)

    if fail_count >= 3:
        print("possible security issue")

    return fail_count

#Heres my checks....
attempts_list = [
    ["FAIL", "FAIL", "FAIL", "SUCCESS"],
    ["FAIL", "FAIL"],
    ["FAIL", "SUCCESS", "SUCCESS", "SUCCESS"]
]

for attempt in attempts_list:
    count_of_failures(attempt)
    print()