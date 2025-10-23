import pytest
from Fizzbuzz import Fizzbuzz

@pytest.mark.parametrize(
    'input_value,expected_output',
    [git branch -M main
     git push-u origin main

        (0, 'fizzbuzz'), (2, '2'), (3, 'fizz'), (5, 'buzz'),
        (9, 'fizz'), (10, 'buzz'), (15, 'fizzbuzz'), (18, 'fizz'),
        (20, 'buzz'), (22, '22'), (24, 'fizz'), (25, 'buzz'),
        (27, 'fizz'), (30, 'fizzbuzz'), (33, 'fizz'),
        (35, 'buzz'), (40, 'buzz'), (45, 'fizzbuzz'),
        (48, 'fizz'), (50, 'buzz'), (51, 'fizz'),
        (60, 'fizzbuzz'), (75, 'fizzbuzz'), (100, 'buzz'),
        (111, 'fizz'), (120, 'fizzbuzz'), (300, 'fizzbuzz'),
        (333, 'fizz'), (500, 'buzz')
    ]
)
def test_fizzbuzz_logic_returns_expected_output(input_value, expected_output):
    result = Fizzbuzz(input_value)
    assert result == expected_output