import modules.shamir_secret_sharing as shamir
from itertools import combinations
from math import floor

def _calculate_par_detection(coefficients):
    coefficient_length = len(coefficients)
    sum_of_coefficient = sum(coeff for coeff in coefficients)
    prod = 1
    for coeff in coefficients:
        prod *= coeff
    root_of_coeff_prods = (prod) ** (1/coefficient_length) 
    return floor(sum_of_coefficient + root_of_coeff_prods) % shamir.PRIME 

def _isCheaterFound(dealer_coefficients, picked_points, picked_shares):
    interpolated_coefficients = shamir.get_interpolation_coefficients(picked_points, picked_shares)
    interpolated_par_detection = _calculate_par_detection(interpolated_coefficients)
    dealer_par_detection = _calculate_par_detection(dealer_coefficients)

    if interpolated_par_detection == dealer_par_detection:
        return False
    else:
        return True
    
def isThereCheating(dealer_coefficients, point_of_shares, threshold):
    combinations_of_picked_point_of_share = list(combinations(point_of_shares, threshold))
    for i in range(len(combinations_of_picked_point_of_share)):
        point, share = zip(*combinations_of_picked_point_of_share[i])
        foundCheater = _isCheaterFound(dealer_coefficients, point, share)
        if foundCheater == True:
            return True
    return False
