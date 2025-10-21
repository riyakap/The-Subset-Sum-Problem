"""

CS3C, Assignment #1, Subset sum
Riya Kapadekar

Implementation of the subset sum algorithm. The problem statement is
given S = {x1, x2,  ..., xn} that is a set of positive integers,
and a t that is a target, find a subset of S whose sum is as large
as possible, but no larger than t.

The pseudocode for the solution is as follows:
initialize Col with the empty subset                    # line 1
loop over all elements x in S                           # line 2
    loop over all subsets, L, that are already in Col   # line 3
        if sum(L) + x <= t, add the subset L + x to Col # line 4
        if sum(L) + x == t, break from both loops       # line 5
of the subsets that are in Col, find the subset L' with the largest sum(L') # line 6

"""

def subset_sum(s, target):
    """
    :param s: This is an input list.
    :param target: This is the target value that we want to achieve or as close as possible.
    :return: A tuple which will contain a maximum sum and the optimal subset where the maximum
            sum should be less than or equal to the target.
    """

    Col = [[]]

    # Loop over all elements in the input list s
    for x in s:
        col_count = len(Col)
        for i in range(col_count):
            L = Col[i]
            L_copy = L.copy()
            sum_L_and_x = sum(L_copy) + x

            # If the sum is less than or equal to the target, then add to Col.
            if sum_L_and_x <= target:
                valid_subset = L_copy + [x]
                Col.append(valid_subset)

                # If the sum matches target, then break from both the loops.
                if sum_L_and_x == target:
                    print(f"Exact target found: {target}")
                    return sum_L_and_x, valid_subset
            else:
                print(f"{sum_L_and_x} is larger than {target} so not adding to Col.")

    L_prime = max(Col, key=sum)
    sum_L_prime = sum(L_prime)
    return sum_L_prime, L_prime

def run_itunes_entry_tests():
    # Test Case 1
    from itunes import iTunesEntryReader
    s = list(iTunesEntryReader("itunes_file.txt"))
    target = 3600
    result_sum, result_subset = subset_sum(s, target) # Run the algorithm
    print(result_sum)
    print(result_subset)



def run_manual_tests():
    # Test Case 1
    print(f"\n{'=' * 50}")  # Print test separator
    print(f"TEST CASE 1")  # Show test number
    print(f"{'=' * 50}")  # Print test separator

    S1 = []  # Input set for test 1
    t1 = 25  # Target for test 1
    result_sum1, result_subset1 = subset_sum(S1, t1)  # Run the algorithm
    print(f"\nFINAL RESULT for S = {S1}, t = {t1}:")  # Show input parameters
    print(f"Maximum sum ≤ {t1}: {result_sum1}")  # Show the sum we achieved
    print(f"Optimal subset: {result_subset1}")  # Show which subset achieved it

    # Test Case 2
    print(f"\n{'=' * 50}")  # Print test separator
    print(f"TEST CASE 2")  # Show test number
    print(f"{'=' * 50}")  # Print test separator

    S1 = [3]  # Input set for test 2
    t1 = 2  # Target for test 2
    result_sum1, result_subset1 = subset_sum(S1, t1)  # Run the algorithm
    print(f"\nFINAL RESULT for S = {S1}, t = {t1}:")  # Show input parameters
    print(f"Maximum sum ≤ {t1}: {result_sum1}")  # Show the sum we achieved
    print(f"Optimal subset: {result_subset1}")  # Show which subset achieved it

    # Test Case 3
    print(f"\n{'=' * 50}")  # Print test separator
    print(f"TEST CASE 3")  # Show test number
    print(f"{'=' * 50}")  # Print test separator

    S1 = [10,8]  # Input set for test 3
    t1 = 4  # Target for test 3
    result_sum1, result_subset1 = subset_sum(S1, t1)  # Run the algorithm
    print(f"\nFINAL RESULT for S = {S1}, t = {t1}:")  # Show input parameters
    print(f"Maximum sum ≤ {t1}: {result_sum1}")  # Show the sum we achieved
    print(f"Optimal subset: {result_subset1}")  # Show which subset achieved it

    # Test Case 4
    print(f"\n{'=' * 50}")  # Print test separator
    print(f"TEST CASE 4")  # Show test number
    print(f"{'=' * 50}")  # Print test separator

    S1 = [10, 8]  # Input set for test 4
    t1 = 9  # Target for test 4
    result_sum1, result_subset1 = subset_sum(S1, t1)  # Run the algorithm
    print(f"\nFINAL RESULT for S = {S1}, t = {t1}:")  # Show input parameters
    print(f"Maximum sum ≤ {t1}: {result_sum1}")  # Show the sum we achieved
    print(f"Optimal subset: {result_subset1}")  # Show which subset achieved it

    # Test Case 5
    print(f"\n{'=' * 50}")  # Print test separator
    print(f"TEST CASE 5")  # Show test number
    print(f"{'=' * 50}")  # Print test separator

    S1 = [10, 8]  # Input set for test 5
    t1 = 20  # Target for test 5
    result_sum1, result_subset1 = subset_sum(S1, t1)  # Run the algorithm
    print(f"\nFINAL RESULT for S = {S1}, t = {t1}:")  # Show input parameters
    print(f"Maximum sum ≤ {t1}: {result_sum1}")  # Show the sum we achieved
    print(f"Optimal subset: {result_subset1}")  # Show which subset achieved it

    # Test Case 6
    print(f"\n{'=' * 50}")  # Print test separator
    print(f"TEST CASE 6")  # Show test number
    print(f"{'=' * 50}")  # Print test separator

    S1 = [20, 12, 22, 15, 25, 19, 29, 18, 11, 13, 17]  # Input set for test 6
    t1 = 200  # Target for test 6
    result_sum1, result_subset1 = subset_sum(S1, t1)  # Run the algorithm
    print(f"\nFINAL RESULT for S = {S1}, t = {t1}:")  # Show input parameters
    print(f"Maximum sum ≤ {t1}: {result_sum1}")  # Show the sum we achieved
    print(f"Optimal subset: {result_subset1}")  # Show which subset achieved it

    # Test Case 7
    print(f"\n{'=' * 50}")  # Print test separator
    print(f"TEST CASE 7")  # Show test number
    print(f"{'=' * 50}")  # Print test separator

    S1 = [25, 27, 3, 12, 6, 15, 9, 30, 21, 19]  # Input set for test 7
    t1 = 50  # Target for test 7
    result_sum1, result_subset1 = subset_sum(S1, t1)  # Run the algorithm
    print(f"\nFINAL RESULT for S = {S1}, t = {t1}:")  # Show input parameters
    print(f"Maximum sum ≤ {t1}: {result_sum1}")  # Show the sum we achieved
    print(f"Optimal subset: {result_subset1}")  # Show which subset achieved it


if __name__ == "__main__":
    run_manual_tests()
    run_itunes_entry_tests()

