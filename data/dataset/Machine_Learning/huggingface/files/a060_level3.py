def list_split(S, step):
    # This function splits the list S into sublists with a specified step.
    # S: The input list to be split.
    # step: The number of sublists to create.
    # Returns: A list of sublists based on the step.
    return [S[i::step] for i in range(step)]
