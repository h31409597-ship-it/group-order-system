from rules import can_create, order_status

LIMIT_CASES = [
    ((2, 100), True),    # TC1
    ((2, 99), False),    # TC2
]

SPECIAL_CASES = [
    ((99,), "on_hold"),  # TC3
    ((100,), "ready"),   # TC4
]


def run_tests():
    for inputs, expected in LIMIT_CASES:
        actual = can_create(*inputs)
        print("LIMIT", inputs, "expected=", expected, "actual=", actual)

    for inputs, expected in SPECIAL_CASES:
        actual = order_status(*inputs)
        print("SPECIAL", inputs, "expected=", expected, "actual=", actual)


if __name__ == "__main__":
    run_tests()
