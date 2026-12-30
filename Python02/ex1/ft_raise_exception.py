#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    res = int(temp_str)
    if (res < 0):
        raise ValueError(f"{res}°C is too cold for plants (min 0°C)")
    if (res > 40):
        raise ValueError(f"{res}°C is too hot for plants (max 40°C)")
    return res


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print("")
    test_cases = ["25", "abc", "100", "-50"]
    for val in test_cases:
        print(f"Input data is '{val}'")
        try:
            temp = input_temperature(val)
            print(f"Temperature is now {temp}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
        print("")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
