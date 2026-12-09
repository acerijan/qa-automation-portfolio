# DummyJSON API Testing with Postman

## 1. Project Overview

**Project:** DummyJSON API Testing  
**Testing Tool:** Postman  
**API:** DummyJSON  
**Base URL:** `https://dummyjson.com`  
**Testing Type:** Manual API Testing, Functional Testing, Positive Testing, Negative Testing, and Response Validation.

### Objective

The objective of this project was to gain hands-on experience with REST API testing using Postman.

The project involved testing different HTTP methods, validating API responses, checking pagination, creating and updating resources, simulating deletion, and testing invalid resource IDs.

## 2. Testing Environment

| Component | Details |
|---|---|
| API platform | DummyJSON |
| Tool | Postman |
| Resource tested | Posts |
| Base URL | `https://dummyjson.com` |
| HTTP methods | GET, POST, PUT, PATCH, DELETE |
| Response format | JSON |
| Test scripts | JavaScript (Postman Scripts) |

### Collection Configuration

A Postman collection named `DummyJSON API Testing` was created.

Collection variable:

| Variable | Value |
|---|---|
| `baseUrl` | `https://dummyjson.com` |

Additional collection variables:

| Variable | Purpose |
|---|---|
| `firstPagePostIds` | Stores post IDs from the first page for pagination comparison. |
| `createdPostId` | Stores the ID returned by the POST request. |

## 3. Test Scenarios and Execution

### TC-API-01: API Health Check

- **Method:** GET
- **Endpoint:** `/test`
- **Purpose:** Verify that the API is responding correctly.
- **Validations:**
  - HTTP status code is 200.
  - Content-Type is JSON.
  - Response status is `ok`.
  - Response method is GET.
  - Response time is below 3000 ms.
- **Result:** Passed (5 assertions).

### TC-API-02: Retrieve All Posts

- **Method:** GET
- **Endpoint:** `/posts?limit=10&skip=0`
- **Purpose:** Retrieve the first page of posts.
- **Validations:**
  - HTTP status code is 200.
  - Posts property is an array.
  - Exactly 10 posts are returned.
  - Pagination values are correct.
  - Total count is a valid number.
  - Each post contains required fields.
  - Post IDs are unique.
- **Result:** Passed (7 assertions).

### TC-API-03: Pagination Testing

- **Method:** GET
- **Endpoint:** `/posts?limit=10&skip=10`
- **Purpose:** Verify that pagination returns the next set of posts.
- **Validations:**
  - HTTP status code is 200.
  - Exactly 10 posts are returned.
  - Skip value is 10.
  - Limit value is 10.
  - Second-page IDs do not overlap with first-page IDs.
  - IDs on the second page are unique.
- **Result:** Passed (6 assertions).

### TC-API-04: Create a New Post

- **Method:** POST
- **Endpoint:** `/posts/add`
- **Purpose:** Test post creation using a JSON request body.

**Sample request body:**

```json
{
  "title": "Learning API Testing with Postman",
  "body": "This is my first automated API testing portfolio project.",
  "userId": 1
}
```

**Validations:**
- HTTP status code is 201 Created.
- Generated ID is a valid number.
- Title matches the submitted value.
- Body matches the submitted value.
- User ID matches the submitted value.
- Response time is below 3000 ms.

**Result:** Passed (6 assertions).

The generated post ID was stored in the `createdPostId` collection variable.

### TC-API-05: Retrieve an Existing Post

- **Method:** GET
- **Endpoint:** `/posts/1`
- **Purpose:** Retrieve a specific existing post using its ID.
- **Validations:**
  - HTTP status code is 200.
  - Returned post ID is 1.
  - Title is a non-empty string.
  - Body is a non-empty string.
  - User ID is a number.
  - Response contains the required post properties.
- **Result:** Passed (6 assertions).

### TC-API-06: Update a Post Using PUT

- **Method:** PUT
- **Endpoint:** `/posts/1`
- **Purpose:** Test full resource update behavior.

**Sample request body:**

```json
{
  "title": "Updated Post Using PUT",
  "body": "Learning full resource updates with Postman.",
  "userId": 1
}
```

**Validations:**
- HTTP status code is 200.
- Updated title is correct.
- Updated body is correct.
- User ID is correct.
- Post ID is correct.
- Response time is below 3000 ms.

**Result:** Passed (6 assertions).

### TC-API-07: Update a Post Using PATCH

- **Method:** PATCH
- **Endpoint:** `/posts/1`
- **Purpose:** Test partial resource update behavior.

**Sample request body:**

```json
{
  "title": "Patched Title Only"
}
```

**Validations:**
- HTTP status code is 200.
- Title is updated correctly.
- Post ID is correct.
- Response contains the body property.
- Response time is below 3000 ms.

**Result:** Request executed; individual assertion count not recorded.

### TC-API-08: Delete a Post

- **Method:** DELETE
- **Endpoint:** `/posts/1`
- **Purpose:** Test resource deletion behavior.

**Validations:**
- HTTP status code is 200.
- Response confirms deletion with `isDeleted: true`.
- Response contains the deleted post ID.
- Deletion timestamp exists in the response.

**Result:** Request executed; individual assertion count not recorded.

### TC-API-09: Negative Testing — Invalid Post ID

- **Method:** GET
- **Endpoint:** `/posts/999999`
- **Purpose:** Verify how the API handles requests for a non-existent resource.

**Validations:**
- HTTP status code is 404 Not Found.
- Error response contains a message.
- Response time is below 3000 ms.

**Result:** Request executed; individual assertion count not recorded.

## 4. Important API Behavior Observed

### DummyJSON Simulated Operations

DummyJSON simulates certain write operations, including POST, PUT, PATCH, and DELETE.

These operations return simulated responses but do not permanently modify the underlying dataset.

During testing, a post created through POST returned a generated ID. A subsequent GET request using that ID returned 404 because the newly created post was not persisted.

This was identified as expected API behavior rather than a confirmed application defect.

The temporary GET-created-post request was removed from the final collection.

## 5. Concepts and Skills Practiced

| Concept | Practical application |
|---|---|
| REST API | Tested endpoints and HTTP methods. |
| HTTP methods | Practiced GET, POST, PUT, PATCH, DELETE. |
| Status codes | Validated 200, 201, and 404 responses. |
| Request body | Sent JSON data through POST, PUT, and PATCH. |
| Query parameters | Tested pagination using limit and skip. |
| Response validation | Checked JSON properties and data types. |
| Assertions | Wrote JavaScript tests in Postman. |
| Collection variables | Stored IDs and reused values between requests. |
| Pagination testing | Compared IDs across different pages. |
| Negative testing | Tested invalid resource IDs. |
| Performance check | Validated response time against a 3000 ms threshold. |

## 6. Key Learnings

- Understood how REST APIs communicate through HTTP requests and responses.
- Learned the difference between PUT and PATCH.
- Practiced validating status codes, response bodies, JSON properties, and data types.
- Learned how to use Postman collection variables to share data between requests.
- Understood pagination and how to detect duplicate records across pages.
- Learned that a failed assertion does not automatically indicate a software defect.
- Understood the difference between simulated API operations and persistent database changes.

## 7. Project Status

Core API testing exercises completed.

**Next improvements:**
- Run the collection using Postman Collection Runner.
- Export the collection and environment.
- Execute the collection using Newman.
- Integrate API test execution into GitHub Actions CI/CD.

---

**Project:** DummyJSON API Testing with Postman  
**Repository:** `qa-automation-portfolio`