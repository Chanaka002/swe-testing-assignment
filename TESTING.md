# Testing Strategy

This project uses a multi-layer testing strategy including unit testing and integration testing.

## Unit Testing

Unit tests check that the calculator functions individually are functioning properly. These examinations are used to test the addition, subtraction, multiplication, and division activities separately.

The edge cases, including division by zero, negative number, and decimals and large numbers, are also tested.

## Integration Testing

Integration tests verify that different parts of the application work together correctly.

Examples include performing a full calculation (5 + 3 = 8) and verifying that the clear function resets the result to zero.

## Testing Pyramid

Most of the tests are unit tests, and they are quick and concentrate on single functions. The fewer integration tests check between component interactions.

## Black-box vs White-box Testing

Unit tests are white-box tests, since they are used to test the internal logic of the calculator functions. Integration tests assume a black-box approach since it ensures that the user interactions are expected to result.

## Functional vs Non-Functional Testing

The project is concerned with the functional testing which is conducted to ensure that the calculator has been properly functional in carrying out arithmetic operations. Non-functional testing e.g. performance or scalability was not covered.

## Regression Testing

The existing test suite can be reused as regression tests. If future updates introduce bugs, running the tests will quickly detect regressions.

## Test Results

| Test Name | Type | Result |
|-----------|------|--------|
| test_addition | Unit | Pass |
| test_subtraction | Unit | Pass |
| test_multiplication | Unit | Pass |
| test_division | Unit | Pass |
| test_negative_numbers | Unit | Pass |
| test_decimal_numbers | Unit | Pass |
| test_large_numbers | Unit | Pass |
| test_divide_by_zero | Unit | Pass |
| test_full_calculation_flow | Integration | Pass |
| test_clear_function | Integration | Pass |
