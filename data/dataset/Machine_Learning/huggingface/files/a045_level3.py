def lps(str): 
    # Determine the length of the input string
    n = len(str) 
    # Initialize a 2D list to store the lengths of palindromic subsequences
    L = [[0 for x in range(n)] for x in range(n)] 
    # Every single character is a palindrome of length 1
    for i in range(n): 
        L[i][i] = 1
    # Check for subsequences of length 2 and above
    for cl in range(2, n+1): 
        for i in range(n-cl+1): 
            j = i+cl-1
            # If the characters match and the subsequence length is 2
            if str[i] == str[j] and cl == 2: 
                L[i][j] = 2
            # If the characters match and the subsequence length is greater than 2
            elif str[i] == str[j]: 
                L[i][j] = L[i+1][j-1] + 2
            # If the characters do not match, take the maximum of the two possible subsequences
            else: 
                L[i][j] = max(L[i][j-1], L[i+1][j]); 
    # Return the length of the longest palindromic subsequence
    return L[0][n-1]
