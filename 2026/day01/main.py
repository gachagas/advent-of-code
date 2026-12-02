
with open(file="input.txt", mode="r") as file:
    # Read the entire content of the file
    content = file.read()

    master_dict = {}
    for item in content.splitlines():
        if item in master_dict:
            master_dict[item] += 1
        else:
            master_dict[item] = 1

    n = 3

    top_n_values: list[str] = []
    min_n_values: list[str] = []

    for _ in range(n):
        print(master_dict)
        max_value = max(master_dict, key=lambda item: master_dict[item])
        min_value = min(master_dict, key=lambda item: master_dict[item])

        top_n_values.append(max_value)
        min_n_values.append(min_value)

        master_dict.pop(max_value)
        master_dict.pop(min_value)

    mult_max = (
        int(top_n_values[0]) * int(top_n_values[1]) * int(top_n_values[2])
    )
    mult_min = (
        int(min_n_values[0]) * int(min_n_values[1]) * int(min_n_values[2])
    )

    print(mult_max)
    print(mult_min)
