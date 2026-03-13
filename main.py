import os
import subprocess

def run_script(script_name):
    print(f"\nRunning {script_name}...")
    result = subprocess.run(["python", script_name])

    if result.returncode != 0:
        print(f"Error while running {script_name}")
        exit()
    else:
        print(f"{script_name} completed successfully")


def main():

    print("\n===============================")
    print("AI Business Intelligence System")
    print("===============================\n")

    # Step 1 Feature Engineering
    run_script("src/feature_engineering.py")

    # Step 2 Customer Segmentation
    run_script("src/rfm_segmentation.py")

    # Step 3 Churn Prediction
    run_script("src/churn_model_xgboost.py")

    # Step 4 Sales Forecasting
    run_script("src/Sales_Forecasting.py")

    # Step 5 Recommendation System
    run_script("src/recommendation_system.py")

    # Step 6 Data Mart for Power BI
    run_script("src/data_mart.py")

    print("\nPipeline Completed Successfully!")
    print("Power BI datasets are ready inside /data folder")


if __name__ == "__main__":
    main()