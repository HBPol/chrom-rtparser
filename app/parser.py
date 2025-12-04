import pandas as pd
from collections import OrderedDict
from datetime import datetime

def parse_csv(df: pd.DataFrame, sample_name: str) -> dict:
    sample_df = df[df["SampleName"] == sample_name].copy()
    sample_df = sample_df.dropna(subset=["% Area", "Retention Time", "Mw"])

    if sample_df.empty:
        return {}

    # Identify the main peak (peak with highest % Area)
    main_peak = sample_df.loc[sample_df["% Area"].idxmax()]

    main_rt = main_peak["Retention Time"]
    main_purity = main_peak["% Area"]
    main_mw = main_peak["Mw"]

    # Extract metadata (same for all rows of the sample)
    date_acquired = main_peak["Date Acquired"]
    try:
        date_only = datetime.strptime(date_acquired, "%d/%m/%Y %H:%M:%S %Z").strftime("%d/%m/%Y")
    except ValueError:
        date_only = date_acquired.split()[0]  # fallback: just take the date part

    vial = main_peak["Vial"]
    injection_volume = main_peak["Injection Volume"]
    total_area = main_peak["Total Area"]

    # Calculate HMW and LMW species
    hmw_species = sample_df[sample_df["Retention Time"] < main_rt]["% Area"].sum()
    lmw_species = sample_df[sample_df["Retention Time"] > main_rt]["% Area"].sum()

    return OrderedDict([
        ("Outcome", ""),
        ("Sample", str(sample_name)),
        # ("Vial": str(vial)),
        ("Retention Time (Min)", round(main_rt, 3)),
        # ("Injection Volume": float(injection_volume)),
        ("HMW species (%)", round(hmw_species, 1)),
        ("Purity (%)", round(main_purity, 1)),
        ("LMW species (%)", round(lmw_species, 1)),
        ("Calculated MW (Da)", int(main_mw)),
        ("Area Difference (%)", ""),
        ("Amount Injected (ug)", ""),
        ("Total Area", int(total_area)),
        ("Attachment", ""),
        ("Comment", ""),
        ("Date", str(date_only))
    ])


