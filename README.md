# GitHub API Test Automation Project 🚀

A test automation project for the public GitHub REST API, built using **Python**, **Pytest**, and the **Requests** library. This project features a lightweight API client and covers critical endpoints, including both positive and negative testing scenarios.

---

## 🛠️ Tech Stack

* **Language**: Python 3
* **Test Framework**: Pytest
* **HTTP Library**: Requests

---

## 📋 Covered Test Cases

The project includes 6 automated test cases based on the API requirements:

1. **`test_get_user`** — Validates retrieving data for a specific user (`/users/{username}`). Asserts the correct `login` value and verifies the presence of required fields (`id`, `type`, `public_repos`).
2. **`test_get_repos`** — Verifies a user's repository list. Asserts that the response list is not empty and validates the internal structure of each repository object.
3. **`test_search_repos`** — Tests repository search functionality using query filters. Asserts that `total_count > 0` and ensures the results strictly match the `per_page=5` limit.
4. **`test_get_gist`** — Fetches public gists, validating the exact limit of 3 returned items and checking nested keys (`id`, `description`, `files`).
5. **`test_rate_limit`** — Inspects current API rate limits, asserting proper nested JSON structure handling and ensuring the limit is `>= 60`.
6. **`test_not_found_user`** — A negative test case that verifies proper error handling, ensuring a `404 Not Found` status code is returned when requesting a non-existent profile.

---

## 🚀 Setup and Execution

### 1. Environment Preparation
Clone the repository, create a virtual environment, and install the required packages from `requirements.txt`:

```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt