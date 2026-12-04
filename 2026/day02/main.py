from utils.loader import read_input

test_inputs = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]
test_answers = [16, 11, 30, 35]


BASE_PATTERN = "roygbv"


def count(input: str, correct_answer: int | None):
    cursor_pos = 0
    distance = 0

    for goal_color in input:
        while True:
            distance += 1
            cursor_pos += 1

            if len(BASE_PATTERN) == cursor_pos:
                cursor_pos = 0

            if BASE_PATTERN[cursor_pos] == goal_color:
                break

    print(distance)
    if correct_answer is not None and distance == correct_answer:
        print("correct!")


def maximize_distance(input: str):

    counts = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
    for item in input:
        counts[item] += 1

    # append couints n number of times each color appears to the base pattern
    final_string = ""
    for key, value in counts.items():
        final_string += key * value

    count(final_string, None)


def main():

    input = read_input(__file__, "input.txt")
    maximize_distance(input)


if __name__ == "__main__":
    main()
