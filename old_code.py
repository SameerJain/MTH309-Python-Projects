from sympy import *


def keep_red(mtx: Matrix) -> Matrix:
    """
    Will clear all rows that arent the first
    """
    if not isinstance(mtx, Matrix):
        raise TypeError(
            f"Expected type Matrix from Sympy Library. Instead got type {type(mtx)}"
        )
    if mtx.shape != (3, 3):  # for loop isnt hardcoded though
        raise ValueError(
            f"Matrix size is invalid for 3x3. RowNum: {mtx.rows} ColNum{mtx.cols}"
        )

    for i in range(1, mtx.rows):
        mtx[i, :] = zeros(1, mtx.cols)

    return mtx


def test_mtx_function(old_mtx: Matrix, new_mtx: Matrix) -> None:
    # Test 1: first row is unchanged
    assert (
        old_mtx[0, :] == new_mtx[0, :]
    ), f"First row is not the same.{old_mtx[0,:]}\n {new_mtx[0,:]}"
    # Test 2: type remains the same Matrix
    assert isinstance(new_mtx, Matrix), f"Type has been changed.{type(new_mtx)}"
    # Test 3: 3x3 is mantained
    assert new_mtx.shape == (3, 3), f"Mtx shape has changed{new_mtx.shape}"
    # Test 4: all rows after first are turned into zeros
    for i in range(1, new_mtx.rows):
        assert new_mtx[i, :] == zeros(
            1, new_mtx.cols
        ), f"Row{i} is not all zeros. {new_mtx[i,:]}"

    # Tests completed
    print("All tests passed.\n")
    print("Old Matrix:")
    display(old_mtx)
    print("New Matrix:")
    display(new_mtx)


test_mtx = Matrix([[1, 1, 1], [123, 3245, 2345], [2345, 23, 134]])
A = keep_red(test_mtx.copy())
test_mtx_function(test_mtx, A)


# Reciation 3/6
K = Matrix([[1, 1, 1], [0, 0, 0], [0, 0, 0]])


def swap_red_and_blue(mtx: Matrix) -> Matrix:
    """
    Swap first and third rows
    """
    if not isinstance(mtx, Matrix):
        raise TypeError(
            f"Expected type Matrix from Sympy Library. Instead got type {type(mtx)}"
        )
    if mtx.shape != (3, 3):  # for loop isnt hardcoded though
        raise ValueError(
            f"Matrix size is invalid for 3x3. RowNum: {mtx.rows} ColNum{mtx.cols}"
        )

    mtx.row_swap(0, 2)  # sympy mthod
    # mtx[0,:], mtx[2,:] = mtx[2,:], mtx[0,:] # Pythonic swap, swaps on stack

    return mtx


def Ex2_test_mtx_function(old_mtx: Matrix, new_mtx: Matrix) -> None:
    # Test 1: first row of old is equal to third row of new
    assert (
        old_mtx[0, :] == new_mtx[2, :]
    ), f"First row of old != Third row of new.{old_mtx[0,:]}\n {new_mtx[2,:]}\n"
    # Test 2: third row of old is equal to first row of new
    assert (
        old_mtx[2, :] == new_mtx[0, :]
    ), f"Third row of old != First row of new. {old_mtx[2,:]}\n {new_mtx[0,:]}\n"
    # Test 3: second row of old is equal to second row of new
    assert (
        old_mtx[1, :] == new_mtx[1, :]
    ), f"Second row of old != Second row of new. {old_mtx[1,:]}\n {new_mtx[1,:]}\n"
    # Test 4: type of new remains the same Matrix
    assert isinstance(new_mtx, Matrix), f"Type has been changed.{type(new_mtx)}"
    # Test 5: shape of new being 3x3 is mantained
    assert new_mtx.shape == (3, 3), f"Mtx shape has changed{new_mtx.shape}"

    # Tests completed
    print("All tests passed.\n")
    print("Old Matrix:")
    display(old_mtx)
    print("New Matrix:")
    display(new_mtx)


test_mtx = Matrix(
    [[1, 10, 10], [0, 1, 0], [10, 10, 11]]
)  # Keep values small so you can still see the balloon
B = swap_red_and_blue(test_mtx.copy())
Ex2_test_mtx_function(test_mtx, B)


# Recit
L = Matrix([], [1, 1, 1], [])


def half_mtx_values(mtx: Matrix) -> Matrix:
    """
    half every value
    """
    if not isinstance(mtx, Matrix):
        raise TypeError(
            f"Expected type Matrix from Sympy Library. Instead got type {type(mtx)}"
        )
    if mtx.shape != (3, 3):  # for loop isnt hardcoded though
        raise ValueError(
            f"Matrix size is invalid for 3x3. RowNum: {mtx.rows} ColNum{mtx.cols}"
        )
    # This way is the most explicit
    for i in range(mtx.rows):
        for j in range(mtx.cols):
            mtx[i, j] = mtx[i, j] * Rational(1, 2)

    return mtx


def Ex3_test_half_mtx_values(old_mtx: Matrix, new_mtx: Matrix) -> None:
    # Test 1: type of new remains the same Matrix
    assert isinstance(new_mtx, Matrix), f"Type has been changed.{type(new_mtx)}"
    # Test 2: shape of new being 3x3 is mantained
    assert new_mtx.shape == (3, 3), f"Mtx shape has changed{new_mtx.shape}"
    # Test 3: each value of new is equal to half of old
    for i in range(new_mtx.rows):
        for j in range(new_mtx.cols):
            assert new_mtx[i, j] == (
                old_mtx[i, j] * Rational(1, 2)
            ), f"Incorrect halved value. Idx: {[i , j]} Old:{old_mtx[i, j]}, New:{new_mtx[i, j]}"

    # Tests completed
    print("All tests passed.\n")
    print("Old Matrix:")
    display(old_mtx)
    print("New Matrix:")
    display(new_mtx)


test_mtx = Matrix([[1, 10, 10], [0, 1, 0], [10, 10, 11]])
C = half_mtx_values(test_mtx.copy())
Ex3_test_half_mtx_values(test_mtx, C)


def average_replace(mtx: Matrix) -> Matrix:
    """ """
    if not isinstance(mtx, Matrix):
        raise TypeError(
            f"Expected type Matrix from Sympy Library. Instead got type {type(mtx)}"
        )
    if mtx.shape != (3, 3):  # for loop isnt hardcoded though
        raise ValueError(
            f"Matrix size is invalid for 3x3. RowNum: {mtx.rows} ColNum{mtx.cols}"
        )

    # for i in range(mtx.rows):

    #     for j in range(mtx.cols):

    return mtx


def Ex4_test_average_replace(old_mtx: Matrix, new_mtx: Matrix) -> None:
    # Test 1: type of new remains the same Matrix
    assert isinstance(new_mtx, Matrix), f"Type has been changed.{type(new_mtx)}"
    # Test 2: shape of new being 3x3 is mantained
    assert new_mtx.shape == (3, 3), f"Mtx shape has changed{new_mtx.shape}"

    # Tests completed
    print("All tests passed.\n")
    print("Old Matrix:")
    display(old_mtx)
    print("New Matrix:")
    display(new_mtx)


test_mtx = Matrix([[1, 10, 10], [0, 1, 0], [10, 10, 11]])
D = average_replace(test_mtx.copy())
Ex4_test_average_replace(test_mtx, D)
