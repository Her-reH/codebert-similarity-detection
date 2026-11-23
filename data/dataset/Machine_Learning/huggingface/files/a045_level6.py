def longest_palindromic_subsequence(s):
    """
    Calculate the length of the longest palindromic subsequence in a string.
    :param s: The input string
    :return: Length of the longest palindromic subsequence
    """
    n = len(s)
    # Create a 1D DP array to store lengths of LPS for substrings
    dp = [1] * n

    for length in range(2, n + 1):  # Length of the substring
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                if length == 2:
                    dp[i] = 2
                else:
                    dp[i] = dp[i + 1] + 2
            else:
                dp[i] = max(dp[i], dp[i + 1])

    return dp[0]
