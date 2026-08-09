from datetime import date, datetime


def calculate_age(birth_date, current_date=None):
    if current_date is None:
        current_date = date.today()

    if birth_date > current_date:
        raise ValueError("Date of birth cannot be in the future.")

    years = current_date.year - birth_date.year
    months = current_date.month - birth_date.month
    days = current_date.day - birth_date.day

    if days < 0:
        months -= 1

        if current_date.month == 1:
            previous_month = 12
            previous_year = current_date.year - 1
        else:
            previous_month = current_date.month - 1
            previous_year = current_date.year

        days_in_previous_month = (
            date(previous_year, previous_month + 1, 1)
            - date(previous_year, previous_month, 1)
        ).days

        days += days_in_previous_month

    if months < 0:
        years -= 1
        months += 12

    return years, months, days


def main():
    try:
        dob_input = input("Enter your date of birth (DD-MM-YYYY): ")
        birth_date = datetime.strptime(dob_input, "%d-%m-%Y").date()

        years, months, days = calculate_age(birth_date)

        print(f"Your age is: {years} years, {months} months, {days} days")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()