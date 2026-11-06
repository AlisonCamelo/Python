#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    res = int(temp_str)
    return res


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print("")
    temp = input_temperature("25")
    print("Input data is '25'")
    print(f"Temperature is now {temp}°C")
    print("")
    try:
        print("Input data is 'abc'")
        input_temperature("abc")
    except ValueError:
        print("Caught input_temperature error:"
              "invalid literal for int() with base 10: 'abc'")
    print("")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
