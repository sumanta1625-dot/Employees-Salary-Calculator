HRA_PERCENT = 20            
MEDICAL_PERCENT = 10        
OTHER_ALLOWANCE_PERCENT = 5 
PF_PERCENT = 12             
OTHER_DEDUCTION_PERCENT = 3 
OVERTIME_HOURLY_RATE = 250  


def calculate_percentage(amount, percent):
    """Calculate a percentage of a given amount."""
    return (amount * percent) / 100


def calculate_overtime(hours, hourly_rate):
    """Calculate overtime payment if overtime hours are positive."""
    if hours > 0:
        return hours * hourly_rate
    else:
        return 0.0


def calculate_gross_salary(basic_salary, hra, medical, other_allowance, overtime_pay):
    """Calculate gross salary including basic, allowances, and overtime."""
    return basic_salary + hra + medical + other_allowance + overtime_pay


def calculate_total_deductions(pf, other_deduction):
    """Calculate total deductions."""
    return pf + other_deduction


def calculate_net_salary(gross_salary, total_deductions):
    """Calculate final net salary after deductions."""
    net = gross_salary - total_deductions
    if net < 0:
        return 0.0
    return net


def get_valid_number(prompt_text, allow_zero=True):
    """Ask the user for a valid non-negative number using a loop and conditions."""
    while True:
        raw = input(prompt_text).strip().replace(",", "")
        if raw.replace(".", "", 1).isdigit():
            value = float(raw)
            if allow_zero and value >= 0:
                return value
            elif not allow_zero and value > 0:
                return value
        print("Invalid input. Please enter a valid positive number.")


def get_non_empty_text(prompt_text):
    """Ask the user for non-empty text using a loop and condition."""
    while True:
        text = input(prompt_text).strip()
        if text != "":
            return text
        print("Input cannot be empty. Please try again.")


def display_salary_statement(
    name,
    emp_id,
    designation,
    basic_salary,
    hra,
    medical,
    other_allowance,
    overtime_hours,
    overtime_pay,
    gross_salary,
    pf,
    other_deduction,
    total_deductions,
    net_salary,
):
    """Display an itemized salary statement for one employee."""
    print("\n" + "=" * 50)
    print("           ITEMIZED SALARY STATEMENT")
    print("=" * 50)
    print(f"Employee Name    : {name}")
    print(f"Employee ID      : {emp_id}")
    print(f"Designation      : {designation}")
    print("-" * 50)
    print("EARNINGS & ALLOWANCES:")
    hra_label = f"House Rent Allowance ({HRA_PERCENT}%)"
    medical_label = f"Medical Allowance ({MEDICAL_PERCENT}%)"
    other_allow_label = f"Other Allowances ({OTHER_ALLOWANCE_PERCENT}%)"
    overtime_label = f"Overtime ({overtime_hours:.1f}h @ {OVERTIME_HOURLY_RATE})"
    pf_label = f"Provident Fund ({PF_PERCENT}%)"
    other_ded_label = f"Other Deductions ({OTHER_DEDUCTION_PERCENT}%)"

    print(f"  {'Basic Salary':<28}: {basic_salary:10.2f}")
    print(f"  {hra_label:<28}: {hra:10.2f}")
    print(f"  {medical_label:<28}: {medical:10.2f}")
    print(f"  {other_allow_label:<28}: {other_allowance:10.2f}")
    print(f"  {overtime_label:<28}: {overtime_pay:10.2f}")
    print(f"  {'Gross Salary':<28}: {gross_salary:10.2f}")
    print("-" * 50)
    print("DEDUCTIONS:")
    print(f"  {pf_label:<28}: {pf:10.2f}")
    print(f"  {other_ded_label:<28}: {other_deduction:10.2f}")
    print(f"  {'Total Deductions':<28}: {total_deductions:10.2f}")
    print("-" * 50)
    print(f"  {'NET SALARY PAYABLE':<28}: {net_salary:10.2f}")
    print("=" * 50)


def main():
    print("=== Employee Salary Calculator ===")

    while True:
        raw = input("Enter the number of employees: ").strip()
        if raw.isdigit() and int(raw) > 0:
            num_employees = int(raw)
            break
        else:
            print("Number of employees must be a whole number of at least 1.")

    total_salary_payable = 0.0
    for i in range(1, num_employees + 1):
        print(f"\n--- Enter Details for Employee {i} ---")
        name = get_non_empty_text("Employee Name: ")
        emp_id = get_non_empty_text("Employee ID: ")
        designation = get_non_empty_text("Designation: ")
        basic_salary = get_valid_number("Basic Salary: ", allow_zero=False)
        overtime_hours = get_valid_number("Overtime Hours: ", allow_zero=True)
        hra = calculate_percentage(basic_salary, HRA_PERCENT)
        medical = calculate_percentage(basic_salary, MEDICAL_PERCENT)
        other_allowance = calculate_percentage(basic_salary, OTHER_ALLOWANCE_PERCENT)

        overtime_pay = calculate_overtime(overtime_hours, OVERTIME_HOURLY_RATE)

        pf = calculate_percentage(basic_salary, PF_PERCENT)
        other_deduction = calculate_percentage(basic_salary, OTHER_DEDUCTION_PERCENT)

        gross_salary = calculate_gross_salary(
            basic_salary, hra, medical, other_allowance, overtime_pay
        )
        total_deductions = calculate_total_deductions(pf, other_deduction)
        net_salary = calculate_net_salary(gross_salary, total_deductions)

        total_salary_payable = total_salary_payable + net_salary

        display_salary_statement(
            name,
            emp_id,
            designation,
            basic_salary,
            hra,
            medical,
            other_allowance,
            overtime_hours,
            overtime_pay,
            gross_salary,
            pf,
            other_deduction,
            total_deductions,
            net_salary,
        )

    print("\n" + "#" * 50)
    print(f"Total Employees Processed : {num_employees}")
    print(f"Total Salary Payable      : {total_salary_payable:.2f}")
    print("#" * 50)


if __name__ == "__main__":
    main()
