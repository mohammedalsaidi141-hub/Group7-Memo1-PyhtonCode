
"""
CHPE4512 – Memo 1
Water–Gas Shift Stoichiometric Calculator
With Multiple Conversion Comparison
"""

import pandas as pd


# ============================================================
# REACTION DEFINITION
# ============================================================

nu = {
    "CO": -1,
    "H2O": -1,
    "CO2": 1,
    "H2": 1,
    "CH4": 0
}

MW = {
    "CO": 28,
    "H2O": 18,
    "CO2": 44,
    "H2": 2,
    "CH4": 16
}

wet_feed_fraction = {
    "H2O": 0.600,
    "CO": 0.200,
    "H2": 0.120,
    "CO2": 0.060,
    "CH4": 0.020
}

total_wet_feed = 9167.5 + 13751.2
F0 = {s: wet_feed_fraction[s] * total_wet_feed for s in wet_feed_fraction}
key_species = "CO"

# Multiple conversions for comparison
conversion_list = [0.80, 0.90, 0.9733]


# ============================================================
# FUNCTIONS
# ============================================================

def calculate_molar_flows(nu, F0, X, key_species):
    FA0 = F0[key_species]
    return {s: F0[s] + nu[s] * FA0 * X for s in nu}


def calculate_mole_fractions(F):
    total = sum(F.values())
    return {s: F[s] / total for s in F}


def calculate_mass_fractions(F, MW):
    mass_flow = {s: F[s] * MW[s] for s in F}
    total_mass = sum(mass_flow.values())
    mass_frac = {s: mass_flow[s] / total_mass for s in F}
    return mass_flow, mass_frac


def generate_stoich_table(nu, F0, F, X, key_species):
    FA0 = F0[key_species]
    rows = []
    for s in nu:
        change = nu[s] * FA0 * X
        rows.append([s, nu[s], F0[s], change, F[s]])

    return pd.DataFrame(rows,
                        columns=["Species",
                                 "νi",
                                 "Fi0 (kmol/h)",
                                 "Change (kmol/h)",
                                 "Fi (kmol/h)"])


# ============================================================
# MAIN
# ============================================================

def main():

    comparison_rows = []

    print("\nWATER–GAS SHIFT MULTI-CONVERSION ANALYSIS")
    print("="*65)

    for X in conversion_list:

        print(f"\nResults for CO Conversion = {X*100:.2f}%")

        F_out = calculate_molar_flows(nu, F0, X, key_species)

        stoich_table = generate_stoich_table(nu, F0, F_out, X, key_species)
        print("\nStoichiometric Table:")
        print(stoich_table.to_string(index=False))

        mole_frac = calculate_mole_fractions(F_out)
        mass_flow, mass_frac = calculate_mass_fractions(F_out, MW)

        # Store comparison data
        row = {"Conversion": X}
        for s in F_out:
            row[f"F_{s} (kmol/h)"] = F_out[s]
        comparison_rows.append(row)

        # Export individual case
        stoich_table.to_csv(f"WGS_stoich_X_{X}.csv", index=False)

    # Create comparison table
    comparison_df = pd.DataFrame(comparison_rows)

    print("\nCOMPARISON TABLE (All Conversions):")
    print(comparison_df.to_string(index=False))

    comparison_df.to_csv("WGS_conversion_comparison.csv", index=False)

    print("\nAll files exported successfully.")


if __name__ == "__main__":
    main()