def get_float(message):
    while True:
        try:
            value = float(input(message))
            if value < 0:
                print("Value cannot be negative. Try again.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number.")


def get_employee_details():
    print("\n--- Employee Details ---")

    name = input("Enter employee name: ")
    emp_id = input("Enter employee ID: ")
    designation = input("Enter designation: ")

    basic_salary = get_float("Enter basic salary: ")

    return name, emp_id, designation, basic_salary


def calculate_salary(basic_salary):
    print("\n--- Salary Calculation ---")

    hra_rate = get_float("Enter HRA percentage: ")
    medical = get_float("Enter medical allowance: ")
    other = get_float("Enter other allowance: ")
    pf_rate = get_float("Enter PF deduction percentage: ")
    other_deduction = get_float("Enter other deductions: ")

    overtime_hours = get_float("Enter overtime hours: ")
    hourly_rate = get_float("Enter fixed overtime hourly rate: ")

    hra = basic_salary * hra_rate / 100
    pf = basic_salary * pf_rate / 100

    gross_salary = basic_salary + hra + medical + other

    overtime_pay = overtime_hours * hourly_rate

    total_deductions = pf + other_deduction

    net_salary = gross_salary + overtime_pay - total_deductions

    return {
        "HRA": hra,
        "Medical Allowance": medical,
        "Other Allowance": other,
        "PF Deduction": pf,
        "Other Deductions": other_deduction,
        "Gross Salary": gross_salary,
        "Overtime Payment": overtime_pay,
        "Total Deductions": total_deductions,
        "Net Salary": net_salary
    }


def display_salary(name, emp_id, designation, salary):
    print("\n" + "=" * 45)
    print("          EMPLOYEE SALARY STATEMENT")
    print("=" * 45)

    print("Employee Name :", name)
    print("Employee ID   :", emp_id)
    print("Designation   :", designation)

    print("-" * 45)
    for item, amount in salary.items():
        print(f"{item:<25}: Rs. {amount:.2f}")

    print("=" * 45)


def main():
    print("EMPLOYEE SALARY CALCULATOR")
    print("-" * 35)

    total_payable = 0

    number = int(get_float("Enter number of employees: "))

    for i in range(number):
        print(f"\nEmployee {i + 1}")

        name, emp_id, designation, basic_salary = (
            get_employee_details()
        )

        salary = calculate_salary(basic_salary)

        display_salary(name, emp_id, designation, salary)

        total_payable += salary["Net Salary"]

    print("\n" + "=" * 45)
    print("TOTAL SALARY PAYABLE FOR ALL EMPLOYEES")
    print(f"Rs. {total_payable:.2f}")
    print("=" * 45)


if __name__ == "__main__":
    main()