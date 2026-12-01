from random import sample
from modules.cheating_detection import isThereCheating
import modules.shamir_secret_sharing as shamir

def main():
    secret = 76
    n = 10
    threshold = 3
    chosen_share_points = 5

    # Create Polynomial
    dealer_polynomial = shamir.create_polynomial(secret, threshold)

    # Create n shares
    point_of_shares = shamir.create_shares(n, dealer_polynomial)

    # Pick sample of share points 
    picked_point_of_shares = sample(point_of_shares, k = chosen_share_points)
    picked_points, picked_share_value = zip(*picked_point_of_shares)

    # interpolation
    interpolation_coefficients = shamir.get_interpolation_coefficients(picked_points, picked_share_value)
    recovered_secret = shamir.lagrange_interpolation(0, picked_points, picked_share_value)

    # check cheating
    cheatingCheck = isThereCheating(dealer_polynomial, picked_point_of_shares, threshold)

    # display the result

    print(" ")
    print("-----------Uncheated secret ----------------")
    print(" ")

    print(f"Dealer Polynomial: {dealer_polynomial}")
    print(f"Point of shares: {point_of_shares}")
    print(f"Picked point of shares: {picked_point_of_shares}")
    print(f"Secret after interpolation: {recovered_secret}")
    print(f"polynomial interpolation coefficients: {interpolation_coefficients}")
    print(f"Check Cheating: {cheatingCheck}")

    print(" ")
    print("-----------Cheated secret ----------------")
    print(" ")

    #delete arbitraty element and add arbitrary point
    removed_point = 4
    picked_point_of_shares.pop(removed_point-1)
    picked_point_of_shares.insert(removed_point-1, (removed_point, 50))

    picked_points, picked_share_value = zip(*picked_point_of_shares)
    print(f"Modified point of shares: {picked_point_of_shares}")

    # interpolation
    interpolation_coefficients = shamir.get_interpolation_coefficients(picked_points, picked_share_value)
    recovered_secret = shamir.lagrange_interpolation(0, picked_points, picked_share_value)

    # check cheating
    cheatingCheck = isThereCheating(dealer_polynomial, picked_point_of_shares, threshold)

    print(f"Secret after interpolation: {recovered_secret}")
    print(f"polynomial interpolation coefficients: {interpolation_coefficients}")
    print(f"Check Cheating: {cheatingCheck}")

if __name__ == "__main__":
    main()
