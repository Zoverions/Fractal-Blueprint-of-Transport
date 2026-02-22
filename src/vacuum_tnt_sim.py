def calculate_vtn_efficiency(velocity, pressure_pa):
    rho_sea_level = 1.225
    reduction_factor = pressure_pa / 101325.0
    rho_tube = rho_sea_level * reduction_factor

    # Drag reduction factor
    drag_reduction = 1.0 / reduction_factor
    # Power for 1000km/h pod
    p_req = 0.5 * rho_tube * (velocity**2) * 0.2 * 10
    return drag_reduction, p_req

# Example: 10 Pa operating pressure (Soft Vacuum)
dr, p = calculate_vtn_efficiency(300, 10)
print(f"Drag Reduction: {dr:,.0f}x | Power Required: {p/1000:.2f} kW")
