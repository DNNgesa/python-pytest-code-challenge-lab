import pytest
from palindrome import longest_palindromic_substring


@pytest.mark.parametrize(
    "input_str, expected_outputs",
    [
        ("babad", ["bab", "aba"]),
        ("cbbd", ["bb"]),
        ("racecar", ["racecar"]),
        ("forgeeksskeegfor", ["geeksskeeg"]),
        ("abacdfgdcaba", ["aba"]),
    ],
)
def test_basic_palindromes(input_str, expected_outputs):
    result = longest_palindromic_substring(input_str)
    assert result in expected_outputs


@pytest.mark.parametrize(
    "input_str, expected_outputs",
    [
        ("", [""]),
        ("a", ["a"]),
        ("ac", ["a", "c"]),
        ("12321", ["12321"]),
        ("a1b2b1c", ["1b2b1"]),
        ("aaaa", ["aaaa"]),
        ("a" * 1000, ["a" * 1000]),
    ],
)
def test_edge_cases(input_str, expected_outputs):
    result = longest_palindromic_substring(input_str)
    assert result in expected_outputs


@pytest.mark.parametrize("invalid_input", [None, 12345, ["a", "b"], {"s": "aba"}])
def test_invalid_input_raises_type_error(invalid_input):
    with pytest.raises(TypeError):
        longest_palindromic_substring(invalid_input)
