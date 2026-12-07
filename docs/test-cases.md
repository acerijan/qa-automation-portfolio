# SauceDemo – Test Cases

## Login Testing

| ID | Requirement | Test Scenario | Expected Result | Type | Priority |
|---|---|---|---|---|---|
| TC-LOGIN-01 | REQ-01 | Login with valid credentials | User reaches inventory page | Positive, Smoke | High |
| TC-LOGIN-02 | REQ-02 | Login as locked-out user | Appropriate error appears | Negative, EP | High |
| TC-LOGIN-03 | REQ-03 | Login with incorrect password | Login error appears | Negative, EP | High |
| TC-LOGIN-04 | REQ-03 | Login with empty username | Username validation error appears | Negative | Medium |
| TC-LOGIN-05 | REQ-03 | Login with empty password | Password validation error appears | Negative | Medium |

## Product Testing

| ID | Requirement | Test Scenario | Expected Result | Type | Priority |
|---|---|---|---|---|---|
| TC-PROD-01 | REQ-04 | View inventory page | Products are displayed | Positive, Smoke | High |
| TC-PROD-02 | REQ-04 | View product details | Correct product information appears | Positive | Medium |
| TC-PROD-03 | REQ-04 | Sort products by price | Products appear in selected order | Positive | Medium |

## Shopping Cart Testing

| ID | Requirement | Test Scenario | Expected Result | Type | Priority |
|---|---|---|---|---|---|
| TC-CART-01 | REQ-05 | Add one product to cart | Cart badge displays 1 | Positive, Smoke | High |
| TC-CART-02 | REQ-06 | Remove product from cart | Product is removed | Positive, Regression | Medium |
| TC-CART-03 | REQ-05 | Add multiple products | Cart badge displays correct count | Positive | High |
| TC-CART-04 | REQ-06 | Remove all products | Cart becomes empty | Positive | Medium |

## Checkout Testing

| ID | Requirement | Test Scenario | Expected Result | Type | Priority |
|---|---|---|---|---|---|
| TC-CHK-01 | REQ-07 | Proceed to checkout | Checkout information page opens | Positive, Smoke | High |
| TC-CHK-02 | REQ-08 | Submit without first name | Validation error appears | Negative | Medium |
| TC-CHK-03 | REQ-08 | Submit without last name | Validation error appears | Negative | Medium |
| TC-CHK-04 | REQ-08 | Submit without postal code | Validation error appears | Negative | Medium |
| TC-CHK-05 | REQ-09 | Complete checkout with valid details | Order completes successfully | Positive, Smoke | High |
| TC-CHK-06 | REQ-10 | Verify order confirmation | Confirmation message appears | Positive | High |

## Test Execution Instructions

1. Execute each test manually.
2. Record the actual result.
3. Compare actual and expected results.
4. Mark each test Pass, Fail, or Blocked.
5. Create a bug report for reproducible failures.