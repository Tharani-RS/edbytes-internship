# Testing practice: library-loan helpers

## How to run the tests

From this folder, run:

```bash
python -m unittest -v
```

The module uses only Python's standard library (`unittest` and `datetime`).

## Tests added

- `test_member_below_limit_can_borrow`: checks that a member with two loans can borrow one more.
- `test_member_at_limit_cannot_borrow`: checks the exact maximum boundary; a member with three loans cannot borrow another.
- `test_negative_loan_count_raises_value_error`: checks that a negative loan count raises `ValueError`.
- `test_late_return_reports_whole_days_late`: checks that a return three days after the due date reports three days late.
- `test_on_time_return_reports_zero_days_late`: checks that a return on the due date reports zero days late.
- `test_early_return_reports_zero_days_late`: checks that an early return also reports zero days late.

The two supplied example tests for `due_date` and `shelf_code` are retained.

## The bug I found

The new `test_member_at_limit_cannot_borrow` test failed first. It expected `can_borrow(3)` to return `False`, but the supplied function returned `True`.

The incorrect line in `loans.py` was:

```python
return current_loans <= MAX_LOANS
```

This used `<=`, which allowed a member who already had `MAX_LOANS` books to borrow one more. The documented rule says the member may hold at most three books, so borrowing is allowed only while the current count is below the limit. I fixed the comparison to:

```python
return current_loans < MAX_LOANS
```

The negative-count `ValueError` behaviour was left unchanged.

## Final result

After the fix, the complete test suite passes: 8 tests run, `OK`.

One thing I learned: boundary-value tests are useful because an off-by-one comparison can pass ordinary cases while violating the stated limit exactly at its boundary.
