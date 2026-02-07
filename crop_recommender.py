# Crop Recommendation System
# Developed by: Ankit Raj
# Purpose: Recommends crops based on N-P-K soil values using conditional logic.

def recommend_crop(n, p, k):
    print(f"\n--- Analyzing Soil Data ---")
    print(f"Nitrogen: {n} | Phosphorous: {p} | Potassium: {k}")
    
    # Logic based on general agricultural thresholds
    # High Nitrogen, Low Potassium -> Rice
    if n > 80 and p > 40 and k > 40:
        return "Rice (High Nitrogen required)"
    
    # Balanced high nutrients -> Banana
    elif n > 100 and p > 70 and k > 140:
        return "Banana (High nutrients required)"
    
    # Low Nitrogen, High Phosphorous -> Grapes
    elif n < 30 and p > 60 and k > 140:
        return "Grapes (Needs dry conditions)"
    
    # Moderate inputs -> Maize
    elif n > 60 and p > 40 and k > 30:
        return "Maize (Corn)"
        
    # Default for lower nutrient soils or other conditions
    else:
        return "Chickpea / Lentils (Nitrogen-fixing crops recommended)"

# Main execution
if __name__ == "__main__":
    print("=== Agri-Tech Crop Recommender System ===")
    try:
        n_val = float(input("Enter Nitrogen (N) content (0-150): "))
        p_val = float(input("Enter Phosphorous (P) content (0-150): "))
        k_val = float(input("Enter Potassium (K) content (0-150): "))

        if n_val < 0 or p_val < 0 or k_val < 0:
            print("Error: Soil values cannot be negative.")
        else:
            recommendation = recommend_crop(n_val, p_val, k_val)
            print(f"\n>>> Recommended Crop: {recommendation}")
            print("=========================================")
    except ValueError:
        print("Invalid input! Please enter numbers only.")