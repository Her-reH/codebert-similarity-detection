def longest_palindromic_subsequence(s: str) -> int:
    """
    Find the length of the longest palindromic subsequence in the given string.

    A palindromic subsequence is a sequence that reads the same backward as forward.
    This function uses dynamic programming to solve the problem efficiently.

    Parameters:
    s (str): The input string.

    Returns:
    int: The length of the longest palindromic subsequence.
    """
    n = len(s)
    # Create a 2D DP table to store the lengths of the longest palindromic subsequences
    # dp[i][j] represents the length of the longest palindromic subsequence in s[i:j+1]
    dp = [[0] * n for _ in range(n)]

    # Every single character is a palindrome of length 1
    for i in range(n):
        dp[i][i] = 1

    # Fill the DP table for subsequences of length 2 to n
    for length in range(2, n + 1):  # length of the subsequence
        for i in range(n - length + 1):  # starting index of the subsequence
            j = i + length - 1  # ending index of the subsequence
            if s[i] == s[j]:
                # If the characters match, add 2 to the result of the inner subsequence
                dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                # If the characters don't match, take the maximum of the two possible subsequences
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

    # The result is the value in the top-right corner of the DP table
    return dp[0][n - 1]

# Example usage
if __name__ == "__main__":
    test_cases = [
        "bbbab",  # Expected: 4 (bbbb or babb)
        "cbbd",   # Expected: 2 (bb)
        "a",      # Expected: 1 (a)
        "abba",   # Expected: 4 (abba)
        "abcde"   # Expected: 1 (any single character)
    ]

    for test in test_cases:
        result = longest_palindromic_subsequence(test)
        print(f"Input: {test}")
        print(f"Longest Palindromic Subsequence Length: {result}")
        print("---")
