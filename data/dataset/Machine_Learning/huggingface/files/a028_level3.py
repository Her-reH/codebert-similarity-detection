def is_Monotonic(A):
    # Check if the list is either entirely non-decreasing or non-increasing
    # Non-decreasing: Each element is less than or equal to the next
    # Non-increasing: Each element is greater than or equal to the next
    return (all(A[i] <= A[i + 1] for i in range(len(A) - 1)) or
            all(A[i] >= A[i + 1] for i in range(len(A) - 1)))
